from updater_image_dates import UpdaterImageDates

if __name__ == '__main__':
    # folder with photos whose date is to be changed
    folder_name = 'Photos_ToBeChanged'

    # relative change of date
    delta_hours = 1
    delta_minutes = 0
    delta_seconds = 0

    # start updating
    dc = UpdaterImageDates(folder_name=folder_name,
                           move_files_to_new_folder=False)
    dc.start_updating_recording_dates_relatively(delta_hours=delta_hours,
                                                 delta_minutes=delta_minutes,
                                                 delta_seconds=delta_seconds,
                                                 keep_files_with_substring=True,
                                                 substring='IMG_')
