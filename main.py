import ec2_operations
import s3_operations

while True:

    print("\n")
    print("=" * 50)
    print("      AWS RESOURCE PROVISIONING TOOL")
    print("=" * 50)

    print("\nEC2 OPERATIONS")
    print("1. Create Ubuntu EC2 Instance")
    print("2. List EC2 Instances")
    print("3. Start EC2 Instance")
    print("4. Stop EC2 Instance")
    print("5. Terminate EC2 Instance")

    print("\nS3 OPERATIONS")
    print("6. Create S3 Bucket")
    print("7. List S3 Buckets")
    print("8. Delete S3 Bucket")

    print("\n9. Exit")

    choice = input("\nEnter your choice: ").strip()

    if choice == "1":
        ec2_operations.create_instance()

    elif choice == "2":
        ec2_operations.list_instances()

    elif choice == "3":
        ec2_operations.start_instance()

    elif choice == "4":
        ec2_operations.stop_instance()

    elif choice == "5":
        ec2_operations.terminate_instance()

    elif choice == "6":
        s3_operations.create_bucket()

    elif choice == "7":
        s3_operations.list_buckets()

    elif choice == "8":
        s3_operations.delete_bucket()

    elif choice == "9":
        print("\nThank you for using AWS Resource Provisioning Tool.")
        break

    else:
        print("\n❌ Invalid Choice! Please enter a number between 1 and 9.")

    input("\nPress Enter to return to the menu...")