# LiLite 轻哩 · 全能签软件源

给 [全能签 / 轻松签](https://sign.nuosike.com/) 用的 LiLite 订阅源。

内容来自 [liuliuya2333/LiLite](https://github.com/liuliuya2333/LiLite) 的 GitHub Releases（未签名 IPA），转换成全能签源格式。IPA 由原作者提供，本仓库只做格式转换与同步，与原项目作者无关。

## 订阅地址

```
https://raw.githubusercontent.com/Jiwxan/lilite-source/main/docs/appstore.json
```

添加方法：全能签 / 轻松签 → 底部 **App Store** → **软件源** → 右上角 **+** → 粘贴上面的地址 → 添加。

然后在源里安装「轻哩 LiLite」，用你自己的证书签名安装（IPA 是未签名的）。

## 自动更新

电脑上的 Cindy 自动化「LiLite 软件源自动更新」每 6 小时检查一次上游 Release：

- 有新版本 → 运行 `sync_source.py` 重新生成源文件，推送到本仓库；
- 已是最新 → 前置检查脚本直接跳过该轮，不消耗额度。

前置检查脚本：`scripts/schedule-checks/lilite.mjs`（比较 GitHub 最新 Release 与 `docs/appstore.json` 里的版本号）。

手动更新：

```powershell
py -3 sync_source.py
```

脚本会读 `https://api.github.com/repos/liuliuya2333/LiLite/releases`，重写 `docs/appstore.json`。

## 文件说明

- `docs/appstore.json` —— 订阅源本体，全能签格式
- `sync_source.py` —— 从 Releases 生成源文件；环境变量 `LILITE_MAX_VERSIONS`（默认 6）控制保留几个历史版本，`LILITE_OLD_NOTES_LIMIT`（默认 200）控制旧版本更新说明的截断长度
- `scripts/schedule-checks/lilite.mjs` —— 自动化的前置检查，有新版本才放行

## 可选：换成 GitHub Pages 地址

如果希望地址更好看、响应头是 `application/json`，可以在 Settings → Pages 里选 `main` 分支的 `/docs` 目录，之后用：

```
https://Jiwxan.github.io/lilite-source/appstore.json
```

两个地址内容一致，任选其一订阅即可。
