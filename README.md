# LiLite 轻哩 全能签软件源

给 [全能签 / 轻松签](https://sign.nuosike.com/) 用的 LiLite 软件源：从 [liuliuya2333/LiLite](https://github.com/liuliuya2333/LiLite) 的 GitHub Releases 自动同步未签名 IPA，转换为全能签源格式。发布仓库作者与原应用作者无关，IPA 由原仓库提供。

## 订阅地址

```
https://Jiwxan.github.io/lilite-source/appstore.json
```

全能签 / 轻松签 → 底部 **App Store** → **软件源** → 右上角 **+** → 粘贴上面的地址 → 添加，然后在源里安装「轻哩 LiLite」。签名安装即可； IPA 未签名，需要自己的证书。

一键添加（在 iPhone / iPad Safari 打开，已装签名 App 时会自动唤起）：

```
nsk-sign://source?url=https%3A%2F%2FJiwxan.github.io%2Flilite-source%2Fappstore.json
```

（轻松签可把 `nsk-sign` 换成 `esign`。若一键链接不可用，请手动复制订阅地址添加。）

## 自动更新

`.github/workflows/sync.yml` 每 30 分钟检查一次上游 Releases，有变化时运行 `sync_source.py` 重新生成 `docs/appstore.json` 并提交。GitHub Pages 从 `docs/` 目录发布，所以订阅地址固定不变。也可在 Actions 页面手动运行。

## 文件说明

- `sync_source.py`：读取 GitHub Releases API，取每个 Release 的 IPA 和说明，生成源文件。
- `docs/appstore.json`：生成出来的全能签软件源（订阅地址指向这里）。
- `.github/workflows/sync.yml`：定时同步、提交和发布。

## 开启 GitHub Pages

仓库创建后需启用 Pages：Settings → Pages → Build and deployment → Source 选 **Deploy from a branch**，Branch 选 `main`、目录选 `/docs`，保存。若资产不允许自动开，可运行下面这条命令（需要 gh CLI 且已登录）ﺚ

```bash
gh api -X PUT repos/Jiwxan/lilite-source/pages \
  -f build_type=legacy \
  -f source.branch=main \
  -f source.path=/docs
```

启用后几十秒内访问 `https://Jiwxan.github.io/lilite-source/appstore.json` 应能看到 JSON。
