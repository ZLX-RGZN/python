from utils import calculate_bmi,get_bmi_status
try:
    import requests
    HAS_REQUESTS=True
except ImportError:
    HAS_REQUESTS=False
def main():
    print("===BMI===")
    weight=50.0
    height=1.62
    bmi=calculate_bmi(weight,height)
    status=get_bmi_status(bmi)
    print("weight:{}kg".format(weight))
    print("height:{}m".format(height))
    print("BMI:{:.2f}".format(bmi))
    print("result:{}".format(status))
    if HAS_REQUESTS:
	print("[OK]successfully!")
    else:
	print("[WARN]error,please run pip install -r requirements.txt")
if __name__=="__main__":
    main()

print("ZLX2411030144")
