import shutil
from datetime import datetime, timedelta
from pathlib import Path
import piexif


class UpdaterImageDates:
    def __init__(self, folder_name: str):
        self.folder_old = Path(folder_name)
        self.folder_new = self._create_new_folder_given_folder(self.folder_old)

    def start_updating_recording_dates_relatively(self, delta_hours: int, delta_minutes: int) -> None:
        list_files = [f for f in self.folder_old.iterdir() if f.is_file()]

        print(f'Start updating date of {len(list_files)} images')

        for i, file in enumerate(list_files):
            if i % 100 == 0:
                print(f'Processing {i + 1} / {len(list_files)}')

            if not self._check_if_image(file):
                print(f'{file.name} is not an image.')
                continue

            try:
                file_str = str(file)
                exif_dict = piexif.load(file_str)

                self._update_exif_dict_entry_relatively(exif_dict=exif_dict,
                                                        which=piexif.ExifIFD.DateTimeOriginal,
                                                        delta_hours=delta_hours,
                                                        delta_minutes=delta_minutes)

                self._update_exif_dict_entry_relatively(exif_dict=exif_dict,
                                                        which=piexif.ExifIFD.DateTimeDigitized,
                                                        delta_hours=delta_hours,
                                                        delta_minutes=delta_minutes)

                exif_bytes = piexif.dump(exif_dict)
                piexif.insert(exif_bytes, file_str)

                shutil.move(str(file), str(self.folder_new))

            except Exception as e:
                print(f'Error processing {file.name}: {e}')

        print(f'Finished updating date of {len(list_files)} images')

        return

    @staticmethod
    def _update_exif_dict_entry_relatively(exif_dict: dict, which: int, delta_hours: int, delta_minutes: int) -> None:
        old_dt = exif_dict['Exif'][which]
        old_dt_str = old_dt.decode('utf-8')
        old_dt_dt = datetime.strptime(old_dt_str, '%Y:%m:%d %H:%M:%S')

        new_dt_dt = old_dt_dt + timedelta(hours=delta_hours, minutes=delta_minutes)
        new_dt_str = new_dt_dt.strftime('%Y:%m:%d %H:%M:%S')
        new_dt = new_dt_str.encode('utf-8')

        exif_dict['Exif'][which] = new_dt

    # help functions ###################################################################################################
    @staticmethod
    def _create_new_folder_given_folder(folder: Path) -> Path:
        folder_new = folder / 'Photos_updated'
        folder_new.mkdir(exist_ok=False)

        return folder_new

    @staticmethod
    def _check_if_image(file: Path) -> bool:
        image_suffix = {'.jpg', '.jpeg', '.png'}
        return file.suffix.lower() in image_suffix


