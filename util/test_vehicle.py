import pandas as pd

vehicle_df = pd.read_csv('../data/vehicle.csv')
vehicle_df.set_index(vehicle_df.car_plate, inplace = True)
vehicle_df.drop("car_plate", axis=1, inplace = True)
vehicle_dict = dict()

for car_plate, vehicle in vehicle_df.iterrows():
	if vehicle_dict.get(car_plate) is None:
		vehicle_dict[car_plate] = []
	vehicle_dict[car_plate].append(vehicle)

for car_plate, vehicle in vehicle_dict.items():
	if len(vehicle) > 1:
		print(f"{car_plate}: {len(vehicle)}")
	
	