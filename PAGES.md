# apasserbyx 游戏实验室 · v1.0
[作品目录](https://apasserbyx.github.io/game/) · [奶娃生物圈 v0.5](https://apasserbyx.github.io/game/milkbay.html)

本站是独立游戏、程序化世界及技术实验作品目录。GitHub Pages Actions 部署 main 的 docs/，不需要后端。
首页不加载任何三维游戏引擎；游戏独立加载。奶娃的原有所有角色资源、运行 JS、CSS、着色器和存档键均保留；移动到同源 milkbay.html，原存档仍可读取。

## 添加游戏
1. 已明确公开的静态游戏可放入独立 `docs/play/<id>/` 目录。不要上传私有草稿、未经允许的素材、开发机凭据或测试存档。
2. 更新 `portal/games.json`，添加唯一 id、名称、类别、状态、平台、描述和实际入口。非在线作品不填写 play；status 为 local 或 development。在线入口须可运行并经作者确认。
3. 在 `portal/build.py` 的 cover 中增加独立、合法的封面，或复用图形标识。运行 `python portal/build.py` 重建静态首页和既有受保护文件的哈希。若添加新的游戏资产，建议把文件哈希一并录入 docs/ASSET-MANIFEST.json。
4. 本地预览：`python -m http.server 4173 --directory docs`，访问 http://127.0.0.1:4173/。
5. 检查目录筛选、直接体验、原游戏存档兼容和许可后正常提交 main。原 Pages 工作流会校验哈希并部署。

## 奶娃生物圈
保留此前 v0.5：17 套带绿色眼睛的三维角色、个性动作、16 种居民观察任务、自动存档；游戏内部视觉/内容未重做。该作品是非官方非商业同人技术演示，角色权利及素材归属请见 docs/credits.html 与 docs/licenses/。未发布用户原图、私人存档或可编辑 Blender 源文件。
