use exusiai_minecraft_skin::{export_to, validate_bundled, MODELS};
use std::env;
use std::process::ExitCode;

fn print_usage() {
    eprintln!("Usage:");
    eprintln!("  exusiai-minecraft-skin list");
    eprintln!("  exusiai-minecraft-skin validate");
    eprintln!("  exusiai-minecraft-skin export <directory>");
}

fn main() -> ExitCode {
    let args: Vec<String> = env::args().skip(1).collect();
    match args.first().map(String::as_str) {
        Some("list") => {
            for model in MODELS {
                println!(
                    "{}\t{}\t{} bytes",
                    model.file_name(),
                    model.bedrock_geometry(),
                    model.png_bytes().len()
                );
            }
            ExitCode::SUCCESS
        }
        Some("validate") => match validate_bundled() {
            Ok(()) => {
                println!("OK: both bundled skins are 64x64 PNG textures");
                ExitCode::SUCCESS
            }
            Err(error) => {
                eprintln!("Validation failed: {error}");
                ExitCode::FAILURE
            }
        },
        Some("export") => {
            let Some(directory) = args.get(1) else {
                print_usage();
                return ExitCode::FAILURE;
            };
            match export_to(directory) {
                Ok(paths) => {
                    for path in paths {
                        println!("{}", path.display());
                    }
                    ExitCode::SUCCESS
                }
                Err(error) => {
                    eprintln!("Export failed: {error}");
                    ExitCode::FAILURE
                }
            }
        }
        _ => {
            print_usage();
            ExitCode::FAILURE
        }
    }
}
