import boto3

# -----------------------------
# CONFIGURATION
# -----------------------------

REGION = "ap-south-1"

AMI_ID = "ami-01a00762f46d584a1"
INSTANCE_TYPE = "t3.micro"

KEY_PAIR = "EC2Key"

SECURITY_GROUP = "sg-0d1a7caf2a3f4e345"

INSTANCE_NAME = "Provisioned-by-Python"

# -----------------------------

ec2 = boto3.client("ec2", region_name=REGION)

# -----------------------------
# Create EC2 Instance
# -----------------------------

def create_instance():

    instance_name = input("Enter Instance Name: ")

    try:

        response = ec2.run_instances(

            ImageId=AMI_ID,

            InstanceType=INSTANCE_TYPE,

            KeyName=KEY_PAIR,

            SecurityGroupIds=[
                SECURITY_GROUP
            ],

            TagSpecifications=[
                {
                    "ResourceType": "instance",
                    "Tags": [
                        {
                            "Key": "Name",
                            "Value": instance_name
                        }
                    ]
                }
            ],

            MinCount=1,

            MaxCount=1
        )

        instance_id = response["Instances"][0]["InstanceId"]

        print("\n✅ Ubuntu EC2 Instance Created Successfully!")
        print(f"Instance Name : {instance_name}")
        print(f"Instance ID   : {instance_id}")

    except Exception as e:

        print("❌ Error:", e)

# -----------------------------
# List EC2 Instances
# -----------------------------

def list_instances():

    try:

        response = ec2.describe_instances()

        print("\n==============================")
        print(" EC2 INSTANCES ")
        print("==============================")

        for reservation in response["Reservations"]:

            for instance in reservation["Instances"]:

                name = "No Name"

                if "Tags" in instance:

                    for tag in instance["Tags"]:

                        if tag["Key"] == "Name":

                            name = tag["Value"]

                print(f"\nName        : {name}")
                print(f"Instance ID : {instance['InstanceId']}")
                print(f"State       : {instance['State']['Name']}")
                print(f"Type        : {instance['InstanceType']}")

                if "PublicIpAddress" in instance:
                    print(f"Public IP   : {instance['PublicIpAddress']}")

                print("-" * 40)

    except Exception as e:

        print("❌ Error:", e)

# -----------------------------
# Start Instance
# -----------------------------

def start_instance():

    instance_id = input("Enter Instance ID : ")

    try:

        ec2.start_instances(
            InstanceIds=[instance_id]
        )

        print("✅ Instance Started Successfully!")

    except Exception as e:

        print("❌ Error:", e)

# -----------------------------
# Stop Instance
# -----------------------------

def stop_instance():

    instance_id = input("Enter Instance ID : ")

    try:

        ec2.stop_instances(
            InstanceIds=[instance_id]
        )

        print("✅ Instance Stopped Successfully!")

    except Exception as e:

        print("❌ Error:", e)

# -----------------------------
# Terminate Instance
# -----------------------------

def terminate_instance():

    instance_id = input("Enter Instance ID : ")

    try:

        ec2.terminate_instances(
            InstanceIds=[instance_id]
        )

        print("✅ Instance Terminated Successfully!")

    except Exception as e:

        print("❌ Error:", e)