import argparse
import subprocess
import sys
from pathlib import Path


def generate_models(input_file: Path, output_file: Path) -> None:
    """Генерация Pydantic моделей из OpenAPI спецификации"""
    try:
        subprocess.run([
            "datamodel-codegen",
            "--input", str(input_file),
            "--output", str(output_file),
            "--input-file-type", "openapi",
            "--use-title-as-name",
            "--target-python-version", "3.10",
            "--use-field-description",
            "--reuse-model",
            "--output-model-type", "pydantic_v2.BaseModel",
            "--field-constraints"
        ], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Ошибка генерации моделей: {e}")
        sys.exit(1)
    except FileNotFoundError:
        print("Убедитесь, что datamodel-code-generator установлен")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="Генератор Pydantic моделей из OpenAPI спецификации")
    parser.add_argument("-i", "--input", required=True, help="Путь к openapi.json файлу")
    parser.add_argument("-o", "--output", default="api_models.py", help="Выходной файл с моделями")

    args = parser.parse_args()

    input_path = Path(args.input)
    output_path = Path(args.output)

    if not input_path.exists():
        print(f"Файл {input_path} не найден")
        sys.exit(1)

    generate_models(input_path, output_path)
    print(f"Модели успешно сгенерированы в {output_path}")


if __name__ == "__main__":
    main()
