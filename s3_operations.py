import boto3

# -----------------------------
# CONFIGURATION
# -----------------------------

REGION = "ap-south-1"

s3 = boto3.client("s3", region_name=REGION)

# -----------------------------
# Create S3 Bucket
# -----------------------------

def create_bucket():

    bucket_name = input("Enter Bucket Name: ")

    try:

        s3.create_bucket(
            Bucket=bucket_name,
            CreateBucketConfiguration={
                "LocationConstraint": REGION
            }
        )

        print("✅ Bucket Created Successfully!")

    except Exception as e:

        print("❌ Error:", e)


# -----------------------------
# List S3 Buckets
# -----------------------------

def list_buckets():

    try:

        response = s3.list_buckets()

        print("\n==============================")
        print(" S3 BUCKETS ")
        print("==============================")

        if len(response["Buckets"]) == 0:
            print("No buckets found.")
            return

        for bucket in response["Buckets"]:

            print(f"Bucket Name : {bucket['Name']}")
            print("-" * 35)

    except Exception as e:

        print("❌ Error:", e)


# -----------------------------
# Delete S3 Bucket
# -----------------------------

def delete_bucket():

    bucket_name = input("Enter Bucket Name: ")

    try:

        s3.delete_bucket(
            Bucket=bucket_name
        )

        print("✅ Bucket Deleted Successfully!")

    except Exception as e:

        print("❌ Error:", e)