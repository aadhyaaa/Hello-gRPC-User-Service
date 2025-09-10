import grpc
import user_pb2
import user_pb2_grpc

def run():
    channel = grpc.insecure_channel('localhost:50051')
    stub = user_pb2_grpc.UserServiceStub(channel)

    # Create users
    stub.CreateUser(user_pb2.UserRequest(id=1, name="Aadhyaa"))
    stub.CreateUser(user_pb2.UserRequest(id=2, name="Falcon"))

    # Get single user
    response = stub.GetUser(user_pb2.UserId(id=1))
    print("GetUser:", response)

    # List all users
    all_users = stub.ListUsers(user_pb2.Empty())
    print("ListUsers:", all_users)

if __name__ == '__main__':
    run()
