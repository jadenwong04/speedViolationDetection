import pandas

def read_camera_csv(camera_csv: str) -> pandas.DataFrame:
    """
    Parameters:
    1) camera_csv
    - string representing path to a camera event csv file
    
    Description:
    Read camera event csv file and transform timestamp column into datetime object.
    """
    camera_df = pandas.read_csv(camera_csv)
    camera_df['timestamp'] = pandas.to_datetime(camera_df['timestamp'])
    return camera_df