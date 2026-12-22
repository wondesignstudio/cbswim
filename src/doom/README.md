# DOOM for Slow Tiger 94

- `engine/`: [doomgeneric](https://github.com/ozkl/doomgeneric) (GPL-2.0). 바꾼 곳: `i_system.c`(브라우저에서 종료 처리, 외부 프로그램 호출 제거), `i_sound.c`(SDL_mixer include 제거).
- `web/`: 화면·키보드·소리를 브라우저에 잇는 코드 (GPL-2.0). `build.sh`로 빌드해요 (zig cc, wasm32-wasi).
- `opl/`: OPL2 음악 재생. [three-doom](https://github.com/mrdoob/three-doom)에서 가져왔어요 (GPL-2.0, Chocolate Doom / DOSBox DBOPL 기반).
- 게임 데이터 `doom1.wad`: DOOM 셰어웨어 1.9, (C) 1993 id Software.
