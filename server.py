import grpc
from concurrent import futures
import user_pb2
import user_pb2_grpc

# In-memory DB
users = {}

class UserService(user_pb2_grpc.UserServiceServicer):
    def CreateUser(self, request, context):
        users[request.id] = request.name
        return user_pb2.UserResponse(id=request.id, name=request.name)

    def GetUser(self, request, context):
        name = users.get(request.id, "Unknown")
        return user_pb2.UserResponse(id=request.id, name=name)

    def ListUsers(self, request, context):
        all_users = [user_pb2.UserResponse(id=i, name=n) for i, n in users.items()]
        return user_pb2.UserList(users=all_users)

def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    user_pb2_grpc.add_UserServiceServicer_to_server(UserService(), server)
    server.add_insecure_port('[::]:50051')
    server.start()
    print("🚀 gRPC server running on port 50051")
    server.wait_for_termination()

if __name__ == '__main__':
    serve()
