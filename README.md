# Ink battle

- `src/fluid.blood`: the ink fluid solver
- `src/ink.blood`: match rules, shots, computer player, test
- `src/exports.blood`: the functions the browser calls
- `web/index.src.html`: ray tracing shader, touch input, sound, screens
- `web/index.html`: the finished game in one file. Open it in a browser.

Needs Blood 0.0.25, Clang, wasm-ld and Python 3 (on Windows, use WSL).

    blood test        # plays a short bot match and checks the score
    sh build.sh       # rebuilds web/index.html
