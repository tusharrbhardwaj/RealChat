#import socket modoule to create socket of clients and bind them to server
import socket
#threading module helps to run multiple blockes of code simultaneously without waiting for one to finish first.
import threading

class Client:
    '''
    Client class intitiates an object which creates client sockets.
    it contains following methods:
    
    __init__() : initializes object with some pre-set variables
    client_connection() : tries to connect to client and send the client name to the server. Returns an error if there is any counterfeit with any error.
    incoming_msg() : this functions readily accepts the msg that haven redirected from or directly sent from the server.
    send_msg() : radily tries to send msg if any to the server.
    '''
    def __init__(self):
        '''
        client is an socekt instance, so that it can be used throughout the class within different methods
        host contains the ip address of the host to bind with
        port contains the port number to send packages from 
        '''
        self.client = socket.socket()
        self.host = 'localhost'
        self.port = 9999
        
    def client_connection(self):
        '''
        client_connection() connects to server and sends them name of the client connected
        it returns name of the client.
        it returns a error msg if connetions is failed
        '''
        try:
            
            self.client.connect((self.host,self.port))
            cl_name = input("Enter your name please : ").capitalize()
            self.client.send(cl_name.encode())
            
            return cl_name
        
        except:
            print("Could not connect to server. Please check the port_number/IP.")

    def incoming_msg(self):
        '''
        incoming_msg() constantly receives msgs and decodes them to print.
        prints an error msgs if somethings interrupts msg reveieving.
        '''
        try:
            while True:
                msg_recv = self.client.recv(1204).decode()
                if not msg_recv:
                    break
                print(msg_recv)
        except:
            print("Something went wrong with my ears !")
            
    def send_msg(self,name):
        '''
        send_msgs() take self paramters and name as an input.
        it sends msgs to server with the client name to uniquely identify the sender in group broadcast in loop.
        prints an error msg if somehthing interrupts msg transmitting.
        '''
        try:
            while True:
                msg_send = input("You : .. ")
                self.client.send(f"{name} : {msg_send}".encode())
        except:
            print("OOps !! somehthing is wrong with my mouth.. I can not speak !!")
    


def main():
    '''
    main() creates a client object with class Client and after successfull creation two threads, 
    one for incoming_msg() and another for send_msg() methods from claass Client.
    else throws an error.
    '''
    try:
        #Socket to client
        cl_socket = Client()
    except:
        print("Socekt could not be created ! ")
    else:
        name = cl_socket.client_connection()
        #thread for incoming msg to run in an continuous loop
        threading.Thread(target=cl_socket.incoming_msg()).start()
        #thread for sending msg 
        threading.Thread(target=cl_socket.send_msg(name)).start()
        
if __name__ == "__main__":
    main()