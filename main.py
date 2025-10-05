from updater_image_dates import UpdaterImageDates

if __name__ == '__main__':
    # folder with photos whose date is to be changed
    folder_name = 'Photos_ToBeChanged'

    # relative change of date
    delta_hours = -1
    delta_minutes = 0

    # start updating
    dc = UpdaterImageDates(folder_name=folder_name)
    dc.start_updating_recording_dates_relatively(delta_hours=delta_hours, delta_minutes=delta_minutes)
