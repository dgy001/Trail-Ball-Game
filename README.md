# Trail Ball · 双人轨迹对战

A keyboard game for two players sharing a screen. Choose your skills on the opening screen and start a match.

## Play locally

Open `index.html` in a desktop browser, or serve this folder locally.

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Open [localhost:8000](http://127.0.0.1:8000/). No package installation is needed.

| Player | Move | Skill | Throw |
| --- | --- | --- | --- |
| 1 | Arrow keys | Comma | Period |
| 2 | W A S D | Q | E |

两位玩家共用键盘。先在开局界面选择技能，游戏时用方向键或 WASD 移动。主入口为 [index.html](index.html)，另保留 [Trail.html](Trail.html)。

## Check both pages

Run `python3 -m unittest discover -s tests -v` with Chrome installed. Set `CHROME_BIN` if necessary. The test starts a match in each file from a temporary browser profile and checks the Chinese controls, skill selection and first frame. All labels are bundled with the game.
