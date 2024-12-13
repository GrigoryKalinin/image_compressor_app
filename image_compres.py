from PIL import Image
import os 
import yaml


def get_yml_config(config_path: str ="") -> dict:
    with open(config_path, 'r') as config_file:
        config = yaml.load(config_file, Loader=yaml.FullLoader)
    return config

config = get_yml_config('config.yaml')

ALLOWED_EXTENSIONS = config['ALLOWED_EXTENSIONS']
COMPRESS_PERCENT = config['COMPRESS_PERCENT']

def get_path_to_file():
    user_file = input('Enter file name: ').strip().strip('"').strip("'")
    file_path = os.path.abspath(user_file)
    return file_path

def get_extension(file_path):
    file_extension = file_path.split('.')[-1]
    return file_extension

def get_file_name(file_path):
    file_name = file_path.split('/')[-1]
    no_extension = file_name.split('.')[0]
    return no_extension

def compress_image(file_path, compress_percent):
    image = Image.open(file_path)
    new_file_name = f'{get_file_name(file_path)}_compressed.webp'
    image.save(new_file_name, 'webp', quality=compress_percent)

def compress_images_in_dir(dir_path):
    for file_name in os.listdir(dir_path):
        file_path = os.path.join(dir_path, file_name)
        if os.path.isfile(file_path):
            file_extension = get_extension(file_path)
            if file_extension in ALLOWED_EXTENSIONS:
                compress_image(file_path, COMPRESS_PERCENT)


def main():
    print('Выберите действие:')
    print('1. Сжать изображение')
    print('2. Сжать все изображения в директории')
    choice = input('Введите номер действия: ')

    if choice == '1':
        file_path = get_path_to_file()
        file_extension = get_extension(file_path)

        if file_extension not in ALLOWED_EXTENSIONS:
            raise ValueError('Недопустимое расширение файла')
        compress_image(file_path, COMPRESS_PERCENT)

    elif choice == '2':
        dir_path = get_path_to_file()
        compress_images_in_dir(dir_path)

    else:
        print('Некорректный выбор')

if __name__ == '__main__':
    main()