#!/usr/bin/env python3
"""Headless Playwright Chromium renderer + ffmpeg encoder for TomatoMan episodes on GitHub Actions."""
import argparse, json, os, subprocess, sys, time
from pathlib import Path
from playwright.sync_api import sync_playwright


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ep-dir", required=True, type=Path)
    ap.add_argument("--mp4-name", required=True)
    ap.add_argument("--port", type=int, default=18790)
    args = ap.parse_args()

    ep = args.ep_dir.resolve()
    env = os.environ.copy()
    env["PORT"] = str(args.port)
    srv = subprocess.Popen(
        [sys.executable, str(ep / "tools" / "server_render.py"), "serve"],
        cwd=str(ep),
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )
    try:
        for line in srv.stdout:
            print(line, end="", flush=True)
            if "SERVER_READY" in line:
                break

        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True, args=["--no-sandbox"])
            page = browser.new_page(viewport={"width": 1080, "height": 1920})
            page.on("pageerror", lambda err: print(f"PAGE_ERROR: {err}", flush=True))
            page.on("console", lambda msg: print(f"CONSOLE_{msg.type}: {msg.text}", flush=True) if msg.type == "error" else None)
            page.goto(f"http://127.0.0.1:{args.port}/index.html", wait_until="domcontentloaded", timeout=60000)
            page.wait_for_function("() => window.OP && (OP.ready || OP.error)", timeout=60000)
            err = page.evaluate("() => OP.error || null")
            if err:
                raise RuntimeError(f"OP.error: {err}")

            info = page.evaluate("""async () => {
                const dur = OP.duration();
                await fetch('/api/cues', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ duration: dur, cues: OP.cues(), meta: OP.meta() })
                });
                OP.warm();
                return { dur, shots: OP.shots().length, cues: OP.cues().length };
            }""")
            print("SCENE_INFO", json.dumps(info), flush=True)

            if not (ep / "data" / "mix.wav").exists():
                subprocess.run([sys.executable, str(ep / "tools" / "mix.py"), str(ep)], check=True)

            res = page.evaluate("() => OP.renderAll({ concurrency: 8, quality: 0.90 })")
            print("RENDER_START", json.dumps(res), flush=True)

            flag = ep / "review" / "frames_done.flag"
            status_file = ep / "data" / "render_status.json"
            t0 = time.time()
            while not flag.exists():
                time.sleep(3)
                if status_file.exists():
                    st = json.loads(status_file.read_text())
                    if st.get("error"):
                        raise RuntimeError(st["error"])
                    print(f"RENDER_PROGRESS {st.get('current', 0)}/{st.get('total', 0)}", flush=True)
                if time.time() - t0 > 900:
                    raise TimeoutError("Cloud render timed out after 900s")
            browser.close()
    finally:
        srv.terminate()
        srv.wait(timeout=10)

    subprocess.run(
        [sys.executable, str(ep / "tools" / "server_render.py"), "encode", args.mp4_name],
        cwd=str(ep),
        check=True,
    )
    mp4 = ep / "renders" / args.mp4_name
    subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration,size", "-of", "default=noprint_wrappers=1", str(mp4)],
        check=True,
    )


if __name__ == "__main__":
    main()
