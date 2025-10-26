from pymongo import MongoClient
from bson import ObjectId

client = MongoClient("mongodb+srv://youtubepy:you1py23@cluster0.h3tx74g.mongodb.net/")
#Not a good idea to include id and password in code files
#SSL problem is handled by mongo client itself

print(client, "\n")

db = client["yt_manager"]

video_collection = db["videos"]

print(video_collection)

def list_all_videos():
    for video in video_collection.find():
        print(f"ID: {video['_id']}, Name: {video['name']} and Time: {video['time']}")
        #in mongoDB id is stored as _id

def add_video(name, time):
    video_collection.insert_one({"name": name, "time": time})

def update_video(video_id, new_name, new_time):
    video_collection.update_one(
        {'_id': ObjectId(video_id)},
        {"$set": {"name": new_name, "time": new_time}}) 
    
    #ObjectId is used to convert string id to mongoDB object id

def delete_video(video_id):
    video_collection.delete_one({"_id": ObjectId(video_id)})

def main():
    while True:
        print("\nYoutube Manager App")
        print("1. List all videos")
        print("2. Add a new video")
        print("3. Update a video")
        print("4. Delete a video")
        print("5. Exit the App")
        choice = input("Enter your Choice: ")

        if choice == '1':
            list_all_videos()
        elif choice == '2':
            name = input("Enter video name: ")
            time = input("Enter video time: ")
            add_video(name, time)
        elif choice == '3':
            video_id = input("Enter video ID to be updated: ")
            new_name = input("Enter new video name: ")
            new_time = input("Enter new video time: ")
            update_video(video_id, new_name, new_time)
        elif choice == '4':
            video_id = input("Enter the video ID to be deleted: ")
            delete_video(video_id)
        elif choice == '5':
            break
        else:
            print("Invalid Choice!")


if __name__ == "__main__":
    main()