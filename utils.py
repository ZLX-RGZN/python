def calculate_bmi(weight,height):
    if height<=0:
	return 0
    return weight /(height*weight)
def get_bmi_status(bmi):
    if bmi<18.5:
  	return "thin"
    elif bmi<24:
	return "normal"
    else:
	return "heavy"
