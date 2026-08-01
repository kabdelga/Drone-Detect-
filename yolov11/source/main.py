import sahi as si


from sahi.utils.file import download_from_url

# Download test images
download_from_url(
    "https://raw.githubusercontent.com/obss/sahi/main/demo/demo_data/small-vehicles1.jpeg",
    "demo_data/small-vehicles1.jpeg",
)
download_from_url(
    "https://raw.githubusercontent.com/obss/sahi/main/demo/demo_data/terrain2.png",
    "demo_data/terrain2.png",
)


class AI_apis_yolo:
    def __init__(self, name, age):
        print("instructorr")
        print(name)
        print(age)

    

    def catch(self):
        print ("its cat ")
        si



def main():
    print ("iam in main ")
    ahmed=AI_apis_yolo("cat",15)
    ahmed.catch()

if __name__=="__main__":
    main()
    