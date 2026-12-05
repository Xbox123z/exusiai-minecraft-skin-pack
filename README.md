# 新约能天使 Minecraft 皮肤包

![宣传图](media/promo-poster.jpg)

一套以《明日方舟》新约能天使为灵感、原创绘制的 Minecraft 像素皮肤，提供三种语言/平台版本：

- **Java Edition**：Classic 与 Slim 两种 64×64 PNG 皮肤
- **Bedrock Edition（C++）**：可直接导入的 `.mcpack` 皮肤包，含 Classic 与 Slim
- **Rust**：无第三方依赖的 Rust crate，内嵌两张皮肤，可校验并导出 PNG

> 这是非官方粉丝制作项目，与 Mojang、Microsoft、鹰角网络均无关联。角色及相关权利归原权利方所有；请仅作个人、非商业用途。

## 预览

![皮肤正反面预览](media/skin-preview.png)

宣传视频：[`media/promo-video.mp4`](media/promo-video.mp4)

## Java 版

文件：

- [`java/exusiai-classic.png`](java/exusiai-classic.png) — Classic，4 像素宽手臂
- [`java/exusiai-slim.png`](java/exusiai-slim.png) — Slim，3 像素宽手臂

在 Minecraft 启动器或官方皮肤页面选择对应模型后，上传相应 PNG 即可。

## Bedrock C++ 版

文件：[`bedrock/exusiai-covenant-bedrock.mcpack`](bedrock/exusiai-covenant-bedrock.mcpack)

在支持导入的 Bedrock 设备上打开 `.mcpack` 文件，导入后到更衣室/皮肤包中选择：

- 新约能天使 - 经典模型
- 新约能天使 - 纤细模型

皮肤包源码在 [`bedrock-src/`](bedrock-src/)，包含 `manifest.json`、`skins.json`、中英文语言文件与两张 64×64 纹理。

## Rust 版

Rust crate 位于 [`rust/`](rust/)，无第三方依赖。皮肤 PNG 通过 `include_bytes!` 嵌入程序。

```bash
cd rust
cargo test
cargo run -- list
cargo run -- validate
cargo run -- export ./exported-skins
```

也可以作为库使用：

```rust
use exusiai_minecraft_skin::{validate_bundled, SkinModel};

fn main() {
    validate_bundled().unwrap();
    let png = SkinModel::Slim.png_bytes();
    println!("{} bytes", png.len());
}
```

说明：Minecraft 没有官方 Rust Edition；这里的 Rust 版是把同一套皮肤资源做成可嵌入、可校验、可导出的 Rust 包，方便 Rust 工具、启动器或自制客户端集成。

## 重新生成皮肤与宣传素材

```bash
python3 tools/generate_skins.py
python3 tools/make_media.py
```

- `tools/generate_skins.py`：生成 Classic/Slim 皮肤与正反面预览
- `tools/make_media.py`：生成宣传海报与竖屏视频分镜图

## 目录

```text
java/          Java Edition PNG 皮肤
bedrock/       Bedrock .mcpack 成品
bedrock-src/   Bedrock 皮肤包源码
rust/          Rust crate 与内嵌皮肤资源
media/         预览图、宣传海报与视频
tools/         皮肤与宣传素材生成脚本
```

## 许可与声明

- Rust 代码与生成脚本采用 MIT License，见 [`LICENSE`](LICENSE)。
- 皮肤像素画为粉丝制作的原创绘制；本仓库不授予任何底层角色、商标或游戏资产的权利。
- Minecraft 是 Mojang/Microsoft 的商标；《明日方舟》及新约能天使相关权利归其权利方所有。

---

# Exusiai the New Covenant Minecraft Skin Pack

An original pixel-art Minecraft skin inspired by Exusiai the New Covenant from *Arknights*, distributed in three forms:

- **Java Edition:** Classic and Slim 64×64 PNG skins
- **Bedrock Edition (C++):** an importable `.mcpack` containing Classic and Slim variants
- **Rust:** a dependency-free crate embedding both skins, with validation and export commands

This is an unofficial, non-commercial fan-made project and is not affiliated with Mojang, Microsoft, or Hypergryph.
