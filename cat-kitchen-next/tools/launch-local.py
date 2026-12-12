#!/usr/bin/env python3
"""Offline, loopback-only H5 development entry for the user's existing R50.
No upload, extraction, asset export, package generation, or changes to R50.
"""
import argparse
from hashlib import sha256
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import re
import runpy
import shutil
import subprocess
import sys
from zipfile import ZipFile

sys.dont_write_bytecode = True

CHECKOUT = Path(__file__).resolve().parents[1]
ZIP_SHA = "7b7f33ebc7a07751d73c0da9e4df0ccc5f40aa4b6914ffa9880a93727081c12f"
EXPECTED = {
    "supper-20261212": {
        "entrySHA256": "254461a56e3a1a685e4a0bd2f592ff4898b3f036463d881e18b09a54bd9e79ee",
        "screenSHA256": "e17392772e129cb12a27ef9aa260577cca5eef4b8360b3805cec2bbfc1cbcad0",
        "rulesSHA256": "48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae",
        "hostSHA256": "80659096dadfcbc0b545b4bb7267481e74ba34fbc2328007425b5bd050e9c4f6",
        "nativeSHA256": "bad4099f1378f4443d7e0a8e7c21e38209e701c66918b9467d2128b10705e041"
    },
    "studio-20261212": {
        "entrySHA256": "4a23d6e128ad6ac3b88463c03203f3b98fd665af185be98d622e1a7afe1b7a12",
        "screenSHA256": "945a001e7f8585ca2599689f391257f16883d336b0d1893cc84a987d781d2b1c",
        "rulesSHA256": "48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae",
        "hostSHA256": "80659096dadfcbc0b545b4bb7267481e74ba34fbc2328007425b5bd050e9c4f6",
        "nativeSHA256": "bad4099f1378f4443d7e0a8e7c21e38209e701c66918b9467d2128b10705e041"
    },
    "10": {
        "screenSHA256": "75e192607a29e953570ecad333a9190b51198891e5beb634abe1eada147fc897",
        "rulesSHA256": "8e91bde3ddbf76029493b14f2ae2b2e43501c01295b762400313e3a6fe25a941",
        "entrySHA256": "f45888803818722096dc8c1c2448a355921f687db8c328ce05803ea94dc62981",
    },
    "11gdrpmfrwhetmtavr": {
        "screenSHA256": "5cf9895cf479d4d291103680ec608e6c7468f01111a631ebf8ffd377ae492916",
        "rulesSHA256": "48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae",
        "entrySHA256": "f4a50168270bda54244339f71f61fea08bc8cac8c868c319fae524f01948bba5",
        "hostSHA256": "80659096dadfcbc0b545b4bb7267481e74ba34fbc2328007425b5bd050e9c4f6",
        "nativeSHA256": "bad4099f1378f4443d7e0a8e7c21e38209e701c66918b9467d2128b10705e041",
    },
    "11gdrpmfrwhetmtav": {
        "screenSHA256": "0935799450215d18af70a21cfbf01096dd9f8e3791e998b81ddb97b1e895a8e7",
        "rulesSHA256": "48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae",
        "entrySHA256": "c1a06081f47721acae18eeb63c87c989a6598e8868c45eafaf1ee0e9c61192df",
        "hostSHA256": "80659096dadfcbc0b545b4bb7267481e74ba34fbc2328007425b5bd050e9c4f6",
        "nativeSHA256": "bad4099f1378f4443d7e0a8e7c21e38209e701c66918b9467d2128b10705e041",
    },
    "11gdrpmfrwhetmta": {
        "screenSHA256": "5a1ef5889b596694bb11f08f57d6afd6031d1e0e4abc5c23ffd5dc283d8a9a50",
        "rulesSHA256": "48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae",
        "entrySHA256": "ce49ac266342f5306ad696d1e4329db9bbfe5133020b827dcd7da3ac043da80b",
        "hostSHA256": "80659096dadfcbc0b545b4bb7267481e74ba34fbc2328007425b5bd050e9c4f6",
        "nativeSHA256": "bad4099f1378f4443d7e0a8e7c21e38209e701c66918b9467d2128b10705e041",
    },
    "11gdrpmfrwhetmt": {
        "screenSHA256": "509a77994caefbd8dca1b2def8911c66fa1786996666353d40ed87e1b2c2a2df",
        "rulesSHA256": "48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae",
        "entrySHA256": "710bb58f8b333435eaeec2c15b971fd80c6e9074db1aac08cbe80183d3393c64",
        "hostSHA256": "80659096dadfcbc0b545b4bb7267481e74ba34fbc2328007425b5bd050e9c4f6",
        "nativeSHA256": "bad4099f1378f4443d7e0a8e7c21e38209e701c66918b9467d2128b10705e041",
    },
    "11gdrpmfrwhetm": {
        "screenSHA256": "05f17a818bc92123809320ea7d6a6d10a271c2f20977b9fab07d0aaafab3c9fc",
        "rulesSHA256": "48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae",
        "entrySHA256": "869371887e9ed12ec6d4f1875a54a23457c4fc3d3221b94f0a8935cd0855af36",
        "hostSHA256": "80659096dadfcbc0b545b4bb7267481e74ba34fbc2328007425b5bd050e9c4f6",
        "nativeSHA256": "bad4099f1378f4443d7e0a8e7c21e38209e701c66918b9467d2128b10705e041",
    },
    "11gdrpmfrwhet": {
        "screenSHA256": "040a31be471072d01a1f9dcc219e417b03af4de0e0a606f996e8f5d2cde4834f",
        "rulesSHA256": "48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae",
        "entrySHA256": "e8b3863971510e76240fc4c8281fd68e364b17773140c3381200b3103186637a",
        "hostSHA256": "80659096dadfcbc0b545b4bb7267481e74ba34fbc2328007425b5bd050e9c4f6",
        "nativeSHA256": "bad4099f1378f4443d7e0a8e7c21e38209e701c66918b9467d2128b10705e041",
    },
    "11gdrpmfrwhe": {
        "screenSHA256": "be8c24c6a337ab57dd7e2c4f351d327c5acf174a9decead6ce7d20e993682ef3",
        "rulesSHA256": "48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae",
        "entrySHA256": "1788b892ae656b0c70455ce4aade557a71bff29b052236ab5529e3f93318b167",
        "hostSHA256": "80659096dadfcbc0b545b4bb7267481e74ba34fbc2328007425b5bd050e9c4f6",
        "nativeSHA256": "bad4099f1378f4443d7e0a8e7c21e38209e701c66918b9467d2128b10705e041",
    },
    "11gdrpmfrwh": {
        "screenSHA256": "782341805dc7b8ff42041a619a7e0f93990492db4ec03a4a87d39ae6fdd06a92",
        "rulesSHA256": "48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae",
        "entrySHA256": "b4b6df0a39b70a006fac24a696ed76fd205a28da77da79b93bad8d4f33b0c93d",
    },
    "11gdrpmfrw": {
        "screenSHA256": "56448ab527fa663bb540b8d5bd7963e0ce90c7dfaf519506c9590fc5bde6d01e",
        "rulesSHA256": "48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae",
        "entrySHA256": "08a7f2526b22b80e1147dfbea648d55f90354926f7eef178a2d4bc8d7d12e815",
    },
    "11gdrpmfr": {
        "screenSHA256": "055544d2c52839855fc424b7337b0401f6e9cd41b1ca2e5ac798b8cc6710f234",
        "rulesSHA256": "48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae",
        "entrySHA256": "9930dd0f062a1379860f3ab181aec8122796b5aef2f5cb795da0e6c43e92bd40",
    },
    "11gdrpmf": {
        "screenSHA256": "b0064dc86ec53b50a5264ff61399884912573a7aa0c2fa374081fdc609d37f00",
        "rulesSHA256": "48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae",
        "entrySHA256": "67376c521f7c95c7cb188d93f347f961770e8345c3669f47d662dd769164c851",
    },
    "11gdrpm": {
        "screenSHA256": "e965a63a06b7bbb24ba18e74399dc93b9e0e397160e610c15523d34dff8cb023",
        "rulesSHA256": "48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae",
        "entrySHA256": "95a8128e9e1dfa978be6ce8c0017240ff7de30749029d6da7a57eddcbd05ddf9",
    },
    "11gdrp": {
        "screenSHA256": "07a6297da748ba5f3562d8a92b9f8c33879ba42d2ba1d733984e0ac2d8d4e29a",
        "rulesSHA256": "48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae",
        "entrySHA256": "474301130722c1e1172320007babbde0d390e754b82dac30189d03394c8c985e",
    },
    "11gdr": {
        "screenSHA256": "ed2023ca505374ddd2d9c393b0e7b97c557f9a5680538213c1c29f890b6855f5",
        "rulesSHA256": "48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae",
        "entrySHA256": "a4ab48887dab2065c46dea892e928a100f02fd0541248d954ca444dc949eacb5",
    },
    "11gd": {
        "screenSHA256": "b775cc1ce576b3567c6bba7a2ecade2329ed928fd59eca3d28f5e82be0272035",
        "rulesSHA256": "48c27f661f37c3eb3f772796b6021c55cf27917ca00e0ad2e8265cde96f724ae",
        "entrySHA256": "ca3776a61be5dace79548f27cc895b44a2e30d9edf018b37170eabe925a62835",
    },
    "11g": {
        "screenSHA256": "684b3c0b84c198b360b16cb6572f65ed9cca680894e990b5705e0e633caad124",
        "rulesSHA256": "d7f890ec54368b5842496e54df6995101983599eb7b604c6edfd53269b076e6e",
        "entrySHA256": "7f5eb5c3b8b921211f3514a3816ec7d46c2462cac2897c5fdca68d7a70361ebf",
    },
    "11": {
        "screenSHA256": "c56e68fbf4edc4afbd7aa18d6272116426d7aa68fdfe4fa8ba10b41759e4e205",
        "rulesSHA256": "a80d659fcb334201634d6e3d0002ce22520469ca1ee176c0efdb56320209dea4",
        "entrySHA256": "c1a15e78fb9e081478c8b34f79f60a550dc1bfc78d5302aef8165d0c3a988d76",
    },
}
STAGE_ALIASES = {"playtest-20261204": "11gdrpmfrwhetmtavr"}
COMMON = {
    "hostSHA256": "4fce83a029913d0f824338d9fc5f769b606e49121b5670a50560d56d1aea41b2",
    "nativeSHA256": "ed54f25576af07ec35a46275db41c72c14101bba7efe4b987411aaa5c14e7fa9",
}
REQUIRED = ("play.html", "wechat/screen.js", "wechat/rules.js",
            "wechat/game.js", "wechat/game.json")
MEDIA = re.compile(r"""data:[^;,\s"']+;base64,[A-Za-z0-9+/=]+""")


def stream_sha(f):
    h = sha256()
    for block in iter(lambda: f.read(1024 * 1024), b""):
        h.update(block)
    return h.hexdigest()


def validate(zip_path, base):
    with zip_path.open("rb") as f:
        if stream_sha(f) != ZIP_SHA:
            raise ValueError("R50 ZIP does not match the locked SHA256")
    # User extracts their own original separately. Ensure the exact five
    # assembler inputs still match the approved local archive, read-only.
    with ZipFile(zip_path) as archive:
        for name in REQUIRED:
            with archive.open(name) as src, (base / name).open("rb") as dst:
                if stream_sha(src) != stream_sha(dst):
                    raise ValueError("Extracted R50 input differs: " + name)


def assemble(base, stage):
    requested = stage
    stage = STAGE_ALIASES.get(stage, stage)
    if stage == "supper-20261212":
        step = CHECKOUT / "supper"
        builder = runpy.run_path(str(step / "assemble.py"))
    elif stage == "studio-20261212":
        step = CHECKOUT / "studio"
        builder = runpy.run_path(str(step / "assemble.py"))
    elif stage == "11gdrpmfrwhetmtavr":
        step = CHECKOUT / "settlement-audit"
        builder = runpy.run_path(str(step / "assemble-chapter-reward.py"))
    elif stage == "11gdrpmfrwhetmtav":
        step = CHECKOUT / "splash-audit"
        builder = runpy.run_path(str(step / "assemble-water-splash.py"))
    elif stage == "11gdrpmfrwhetmta":
        step = CHECKOUT / "tutorial-audit"
        builder = runpy.run_path(str(step / "assemble-threat-guide.py"))
    elif stage == "11gdrpmfrwhetmt":
        step = CHECKOUT / "tutorial-audit"
        builder = runpy.run_path(str(step / "assemble-wrong-slot-guide.py"))
    elif stage == "11gdrpmfrwhetm":
        step = CHECKOUT / "menu-audit"
        builder = runpy.run_path(str(step / "assemble-lobby-status.py"))
    elif stage == "11gdrpmfrwhet":
        step = CHECKOUT / "hud-audit"
        builder = runpy.run_path(str(step / "assemble-header-title.py"))
    elif stage == "11gdrpmfrwhe":
        step = CHECKOUT / "motion-audit"
        builder = runpy.run_path(str(step / "assemble-expired-hurt.py"))
    elif stage == "11gdrpmfrwh":
        step = CHECKOUT / "motion-audit"
        builder = runpy.run_path(str(step / "assemble-direct-hurt.py"))
    elif stage == "11gdrpmfrw":
        step = CHECKOUT / "motion-audit"
        builder = runpy.run_path(str(step / "assemble-walk-state.py"))
    elif stage == "11gdrpmfr":
        step = CHECKOUT / "map-audit"
        builder = runpy.run_path(str(step / "assemble-district-rail.py"))
    elif stage == "11gdrpmf":
        step = CHECKOUT / "map-audit"
        builder = runpy.run_path(str(step / "assemble-focus-status.py"))
    elif stage == "11gdrpm":
        step = CHECKOUT / "map-audit"
        builder = runpy.run_path(str(step / "assemble-map-status.py"))
    elif stage == "11gdrp":
        step = CHECKOUT / "purchase-ink"
        builder = runpy.run_path(str(step / "assemble-purchase-ink.py"))
    elif stage == "11gdr":
        step = CHECKOUT / "rank-ink"
        builder = runpy.run_path(str(step / "assemble-rank-ink.py"))
    elif stage == "11gd":
        step = CHECKOUT / "dynamo-refund"
        builder = runpy.run_path(str(step / "assemble-dynamo.py"))
    elif stage == "11g":
        step = CHECKOUT / "gutter-refund"
        builder = runpy.run_path(str(step / "assemble-gutter.py"))
    else:
        step = CHECKOUT / ("stage" + stage)
        builder = runpy.run_path(str(step / ("assemble-stage" + stage + ".py")))
    entry, meta, parts = builder["build_sources"](base, CHECKOUT, step)
    expected = {**COMMON, **EXPECTED[stage]}
    if any(meta.get(k) != v for k, v in expected.items()):
        raise ValueError("Unexpected assembled component checkpoint")
    for k, v in parts.items():
        if sha256(v.encode("utf-8")).hexdigest() != expected[k + "SHA256"]:
            raise ValueError("Unexpected component hash: " + k)
    entry_bytes = entry.encode("utf-8")
    if sha256(entry_bytes).hexdigest() != expected["entrySHA256"]:
        raise ValueError("Unexpected H5 content")
    original = MEDIA.findall((base / "play.html").read_text(encoding="utf-8"))
    if len(original) != 45 or MEDIA.findall(entry) != original:
        raise ValueError("Existing 45 media entries changed")
    report = {**expected, "stage": stage, "entryBytes": len(entry_bytes),
              "originalMediaIdentical": len(original)}
    if requested != stage:
        report["requestedStage"] = requested
    return entry_bytes, report


def serve_local(content, port):
    class Handler(BaseHTTPRequestHandler):
        def response(self, body):
            if self.path in ("/", "/play.html"):
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(content)))
                self.send_header("Cache-Control", "no-store")
                self.end_headers()
                if body:
                    self.wfile.write(content)
            elif self.path == "/favicon.ico":
                self.send_response(204)
                self.end_headers()
            else:
                self.send_error(404)

        def do_GET(self):
            self.response(True)

        def do_HEAD(self):
            self.response(False)

    # Only loopback, never a shared directory or external address. The
    # assembled H5 remains in memory; no HTML or asset file is produced.
    with ThreadingHTTPServer(("127.0.0.1", port), Handler) as httpd:
        print("Local H5: http://127.0.0.1:%d/" % httpd.server_port, flush=True)
        print("Ctrl+C to stop. Use a separate port for Stage10 rollback.", flush=True)
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            pass


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--r50-zip", type=Path, required=True)
    p.add_argument("--base", type=Path, required=True,
                   help="User's existing extracted R50 folder containing play.html")
    p.add_argument("--stage", choices=(*EXPECTED, *STAGE_ALIASES), default="11")
    p.add_argument("--serve", action="store_true", help="After verification, run local H5")
    p.add_argument("--port", type=int, default=8765)
    a = p.parse_args()
    if sys.version_info < (3, 10) or not sys.flags.utf8_mode:
        p.error("Use Python 3.10+ with -X utf8")
    if not shutil.which("node"):
        p.error("Node.js 20+ must be available on PATH")
    node_version = subprocess.check_output(["node", "--version"], text=True).strip()
    if not re.fullmatch(r"v\d+\.\d+\.\d+(?:[-+].*)?", node_version) or int(node_version.split(".")[0][1:]) < 20:
        p.error("Use Node.js 20+")
    if not 1024 <= a.port <= 65535:
        p.error("Port must be 1024..65535")
    base = a.base.resolve()
    validate(a.r50_zip.resolve(), base)
    content, report = assemble(base, a.stage)
    print(json.dumps({**report, "node": node_version}, indent=2), flush=True)
    if a.serve:
        serve_local(content, a.port)


if __name__ == "__main__":
    main()
