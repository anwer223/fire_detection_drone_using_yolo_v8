def is_hot_rock(mwir_temp, uv, co2):
   
    return (
        mwir_temp > 120 and 
        uv < 0.05 and 
        co2 < 50 and 
        not is_moving()  # Check IMU for drone motion

    )
