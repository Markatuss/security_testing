from PIL import Image
from PIL.ExifTags import TAGS
import whois

def check_image_metadata(image_path):
    try:
        image = Image.open(image_path)
        exif_data = image._getexif()

        if not exif_data:
            print(" Метаданные не найдены.")
            return

        print("\nМетаданные изображения:\n")
        for tag_id, value in exif_data.items():
            tag = TAGS.get(tag_id, tag_id)
            if tag == 'GPSInfo':
                width = (value[1]+" "+str(float(value[2][0])+float(value[2][1])/60+float(value[2][2])/3600))
                length = (value[3]+" "+str(float(value[4][0])+float(value[4][1])/60+float(value[4][2])/3600))
                value = (str(width)+" "+str(length))
            print(f"{tag}: {value}")

    except FileNotFoundError:
        print("Файл не найден.")
    except Exception as e:
        print(f"Ошибка: {e}")


def check_whois(domain):
    try:
        domain_info = whois.whois(domain)

        print("\nИнформация о домене:\n")
        for key, value in domain_info.items():
            print(f"{key}: {value}")

    except Exception as e:
        print(f"Ошибка запроса: {e}")

def main():
    while True:
        print("\n=== Инструмент информационной безопасности ===")
        print("1. Проверить метаданные фотографии")
        print("2. Проверить WHOIS домена")
        print("3. Выход")

        choice = input("Выберите действие (1–3): ")

        if choice == "1":
            path = input("Введите путь к изображению: ")
            check_image_metadata(path)

        elif choice == "2":
            domain = input("Введите домен (например, google.com): ")
            check_whois(domain)

        elif choice == "3":
            print("Выход из программы.")
            break

        else:
            print("Неверный выбор. Попробуйте снова.")


if __name__ == "__main__":
    main()
