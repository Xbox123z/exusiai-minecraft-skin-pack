//! Embedded Minecraft skin assets and a dependency-free PNG header validator.
//!
//! This crate is the Rust-language distribution of the skin pack. It does not
//! claim to be an official Minecraft edition: it embeds the same 64x64 Java /
//! Bedrock-compatible textures and can validate or export them from Rust code.

use std::fs;
use std::io;
use std::path::{Path, PathBuf};

/// Player model variant.
#[derive(Clone, Copy, Debug, Eq, PartialEq)]
pub enum SkinModel {
    /// Classic 4-pixel-wide arms (`geometry.humanoid.custom` on Bedrock).
    Classic,
    /// Slim 3-pixel-wide arms (`geometry.humanoid.customSlim` on Bedrock).
    Slim,
}

impl SkinModel {
    /// File name used when exporting this variant.
    pub const fn file_name(self) -> &'static str {
        match self {
            Self::Classic => "exusiai-classic.png",
            Self::Slim => "exusiai-slim.png",
        }
    }

    /// Bedrock geometry identifier for this variant.
    pub const fn bedrock_geometry(self) -> &'static str {
        match self {
            Self::Classic => "geometry.humanoid.custom",
            Self::Slim => "geometry.humanoid.customSlim",
        }
    }

    /// Embedded PNG bytes for this variant.
    pub const fn png_bytes(self) -> &'static [u8] {
        match self {
            Self::Classic => include_bytes!("../assets/exusiai-classic.png"),
            Self::Slim => include_bytes!("../assets/exusiai-slim.png"),
        }
    }
}

/// Both bundled variants, in display order.
pub const MODELS: [SkinModel; 2] = [SkinModel::Classic, SkinModel::Slim];

/// Width and height read from a PNG IHDR chunk.
#[derive(Clone, Copy, Debug, Eq, PartialEq)]
pub struct PngDimensions {
    pub width: u32,
    pub height: u32,
}

/// Errors returned by the lightweight PNG validator.
#[derive(Clone, Debug, Eq, PartialEq)]
pub enum SkinError {
    TooShort,
    BadSignature,
    MissingIhdr,
    UnexpectedDimensions(PngDimensions),
}

impl std::fmt::Display for SkinError {
    fn fmt(&self, f: &mut std::fmt::Formatter<'_>) -> std::fmt::Result {
        match self {
            Self::TooShort => write!(f, "PNG data is too short"),
            Self::BadSignature => write!(f, "data does not start with a PNG signature"),
            Self::MissingIhdr => write!(f, "PNG IHDR chunk is missing"),
            Self::UnexpectedDimensions(d) => {
                write!(f, "expected a 64x64 skin, got {}x{}", d.width, d.height)
            }
        }
    }
}

impl std::error::Error for SkinError {}

/// Read the dimensions from a PNG byte slice without decoding the image.
pub fn png_dimensions(bytes: &[u8]) -> Result<PngDimensions, SkinError> {
    const SIGNATURE: &[u8; 8] = b"\x89PNG\r\n\x1a\n";
    if bytes.len() < 24 {
        return Err(SkinError::TooShort);
    }
    if &bytes[..8] != SIGNATURE {
        return Err(SkinError::BadSignature);
    }
    if &bytes[12..16] != b"IHDR" {
        return Err(SkinError::MissingIhdr);
    }
    let width = u32::from_be_bytes([bytes[16], bytes[17], bytes[18], bytes[19]]);
    let height = u32::from_be_bytes([bytes[20], bytes[21], bytes[22], bytes[23]]);
    Ok(PngDimensions { width, height })
}

/// Validate that a byte slice is a modern 64x64 Minecraft skin texture.
pub fn validate_skin(bytes: &[u8]) -> Result<PngDimensions, SkinError> {
    let dimensions = png_dimensions(bytes)?;
    if dimensions.width != 64 || dimensions.height != 64 {
        return Err(SkinError::UnexpectedDimensions(dimensions));
    }
    Ok(dimensions)
}

/// Validate both embedded variants.
pub fn validate_bundled() -> Result<(), SkinError> {
    for model in MODELS {
        validate_skin(model.png_bytes())?;
    }
    Ok(())
}

/// Export both embedded variants into `directory`, creating it if needed.
pub fn export_to(directory: impl AsRef<Path>) -> io::Result<Vec<PathBuf>> {
    let directory = directory.as_ref();
    fs::create_dir_all(directory)?;
    let mut written = Vec::with_capacity(MODELS.len());
    for model in MODELS {
        let path = directory.join(model.file_name());
        fs::write(&path, model.png_bytes())?;
        written.push(path);
    }
    Ok(written)
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn bundled_skins_are_64_by_64() {
        validate_bundled().unwrap();
    }

    #[test]
    fn geometry_names_match_bedrock() {
        assert_eq!(SkinModel::Classic.bedrock_geometry(), "geometry.humanoid.custom");
        assert_eq!(
            SkinModel::Slim.bedrock_geometry(),
            "geometry.humanoid.customSlim"
        );
    }

    #[test]
    fn rejects_non_png_data() {
        assert_eq!(validate_skin(b"not a png"), Err(SkinError::TooShort));
    }
}
