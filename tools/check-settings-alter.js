const fs = require("fs");
const os = require("os");
const path = require("path");
const https = require("https");

const SNAKE_URL = "https://googlesnakemods.com/v/current/snake.js";
const SNAKE_CACHE = path.join(os.tmpdir(), "snake_current.js");

function fetchText(url) {
  return new Promise((resolve, reject) => {
    https
      .get(url, (res) => {
        if (res.statusCode >= 300 && res.statusCode < 400 && res.headers.location) {
          fetchText(res.headers.location).then(resolve, reject);
          return;
        }
        if (res.statusCode !== 200) {
          reject(new Error(`HTTP ${res.statusCode} for ${url}`));
          return;
        }
        const chunks = [];
        res.on("data", (c) => chunks.push(c));
        res.on("end", () => resolve(Buffer.concat(chunks).toString("utf8")));
      })
      .on("error", reject);
  });
}

function flattenV14(snakeCode) {
  return snakeCode.replace(/([\w$]?)\n(?!\/\/)(?=([\w$]?))/g, (m, a, b) => (a && b ? a + " " : a));
}

async function loadSnake() {
  if (fs.existsSync(SNAKE_CACHE) && fs.statSync(SNAKE_CACHE).size > 10000) {
    return fs.readFileSync(SNAKE_CACHE, "utf8");
  }
  const code = await fetchText(SNAKE_URL);
  fs.writeFileSync(SNAKE_CACHE, code);
  return code;
}

async function main() {
  const snake = flattenV14(await loadSnake());
  const saverSrc = fs.readFileSync("Libraries/SettingsSaver.js", "utf8");

  global.window = global;
  global.catchError = function () {
    return false;
  };
  String.prototype.assertReplace = function (re, rep) {
    re.lastIndex = 0;
    if (!this.match(re)) throw new Error("miss " + re);
    re.lastIndex = 0;
    return this.replace(re, rep);
  };

  eval(saverSrc);

  const patterns = {
    reset: /;[a-z]\.reset\(\);return!0\}/,
    stop: /stop\(a\){/,
    p7: /([a-zA-Z0-9_$]{1,8})=function\(a,b,c,d=-1\)\{d=d!==-1\?d:([a-zA-Z0-9_$]{1,8})\(a,b\);for\(var e=0;e<b\.children\.length/,
    Ec: /([a-zA-Z0-9_$]{1,8})\(\)\{var a=this\.menu;a\.wa="settings";/,
  };
  let failed = false;
  for (const [name, re] of Object.entries(patterns)) {
    const ok = !!snake.match(re);
    console.log(name, ok);
    if (!ok) failed = true;
  }

  const out = window.SettingsSaver.alterCode(snake);
  const hasP7 = out.includes("window._puddingSnakeP7");
  const hasEc = out.includes('window._puddingSnakeMenu=a;a.wa="settings"');
  console.log("alterCode ok");
  console.log("has p7", hasP7);
  console.log("has Ec capture", hasEc);
  if (!hasP7 || !hasEc) failed = true;
  process.exit(failed ? 1 : 0);
}

main().catch((e) => {
  console.error(e);
  process.exit(1);
});
