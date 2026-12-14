from pathlib import Path
import vtracer


def main():
    raw_path = input("Enter the image filename or path: ").strip()
    raw_path = raw_path.strip('"').strip("'")
    image_path = Path(raw_path).expanduser()

    if not image_path.is_file():
        print(f"File not found: {image_path}")
        return

    output_path = image_path.with_name(f"{image_path.stem}_vector.svg")

    try:
        vtracer.convert_file(str(image_path), str(output_path))
    except Exception as error:
        print(f"Conversion failed: {type(error).__name__}: {error}")
        return

    print(f"SVG saved to: {output_path.resolve()}")


if __name__ == "__main__":
    main()