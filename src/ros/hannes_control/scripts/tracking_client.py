#!/usr/bin/env python3

import rospy
from std_msgs.msg import Float32, String
import socket
import subprocess
import os
import signal
import time
import queue
import threading

INTERFACE_EXECUTABLE = os.environ.get(
    'HANNES_INTERFACE_EXECUTABLE',
    '/home/developer/catkin_ws/src/hannes_interface/publish/Hannes_Interface_ConsoleApp',
)

class TcpClientNode:

    def __init__(self, host='127.0.0.1', port=1992):
        rospy.init_node('tcp_socket_client', anonymous=True)
        
        self.host = host
        self.port = port
        self.sock = None
        self.external_proc = None

        # Avvia Hannes_Interface_ConsoleApp
        self.start_communication_manager()
        rospy.sleep(2)

        # Shutdown function
        rospy.on_shutdown(self.close)

        # Connessione al socket
        try:
            self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.sock.connect((self.host, self.port))

            rospy.loginfo(f"Connesso a {self.host}:{self.port}")
            ack = self.sock.recv(1024).decode('utf-8').strip()
            rospy.loginfo(f"Ack ricevuto: {ack}")

        #create a publisher for the position and one for log messages and also a queue for commands
            self.command_queue = queue.Queue() #crea una queue di nome command_queue di dimensione infinita
        
            self.position_pub = rospy.Publisher('/hand/position', Float32, queue_size=10) 

            self.speed_pub = rospy.Publisher('/hand/speed', Float32, queue_size=10) 

            self.current_pub = rospy.Publisher('/hand/current', Float32, queue_size=10) 

            self.logging_control_pub = rospy.Publisher('/hand/logging_control', String, queue_size=10) #crea un publisher per il logging

        except Exception as e:
            rospy.logerr(f"Errore di connessione: {e}")
            

    def start_communication_manager(self):
        """Esegue l'app Hannes_Interface_ConsoleApp"""

        try:
            self.external_proc = subprocess.Popen([INTERFACE_EXECUTABLE], preexec_fn=os.setsid)
            rospy.loginfo("Hannes_Interface_ConsoleApp avviato")
        except Exception as e:
            rospy.logerr(f"Errore avviando Hannes_Interface_ConsoleApp: {e}")


    def stop_thread_communication_manager(self):
        """Termina il processo esterno"""

        if self.external_proc:
            try:
                os.killpg(os.getpgid(self.external_proc.pid), signal.SIGTERM)
                rospy.loginfo("Hannes_Interface_ConsoleApp terminato")
            except Exception as e:
                rospy.logwarn(f"Errore terminando processo esterno: {e}")


    def send_command(self, command_str, ack=''):
        """Invia un comando e aspetta l'ack come risposta"""
        
        if not self.sock:
            rospy.logwarn("Socket non disponibile.")
            return None

        try:
            self.sock.sendall((command_str).encode('utf-8'))
            rospy.loginfo(f"Comando inviato: {command_str.strip()}") #the strip command removes useless characters from the string
             # rospy.sleep(1)  
            ack = self.sock.recv(1024).decode('utf-8').strip()
            rospy.loginfo(f"Ack ricevuto: {ack}")
            return ack

        except Exception as e:
            rospy.logerr(f"Errore durante invio/ricezione: {e}")
            return None
        
    def get_position(self):
        """Ottieni la posizione corrente"""
    
        if not self.sock:
            rospy.logwarn("Socket non disponibile.")
            return None

        try:
            self.sock.sendall(("GET PRM Position").encode('utf-8'))
            ack = self.sock.recv(1024).decode('utf-8').strip()

            ## Pubblica la posizione su un topic ROS
            position = float(ack)
            self.position_pub.publish(position)

            return position

        except Exception as e:
            rospy.logerr(f"Errore durante invio/ricezione: {e}")
            return None
        
    def get_speed(self):
        """Ottieni la speed corrente"""
    
        if not self.sock:
            rospy.logwarn("Socket non disponibile.")
            return None

        try:
            self.sock.sendall(("GET PRM Speed").encode('utf-8'))
            ack = self.sock.recv(1024).decode('utf-8').strip()

            ## Pubblica la speed su un topic ROS
            speed = float(ack)
            self.speed_pub.publish(speed)

            return speed

        except Exception as e:
            rospy.logerr(f"Errore durante invio/ricezione: {e}")
            return None    
        
    def get_current(self):
        """Ottieni la current corrente"""
    
        if not self.sock:
            rospy.logwarn("Socket non disponibile.")
            return None

        try:
            self.sock.sendall(("GET PRM Current").encode('utf-8'))
            ack = self.sock.recv(1024).decode('utf-8').strip()

            ## Pubblica la current su un topic ROS
            current = float(ack)
            self.current_pub.publish(current)

            return current

        except Exception as e:
            rospy.logerr(f"Errore durante invio/ricezione: {e}")
            return None    
    
    def command_loop(self, stop_thread):
        rate = rospy.Rate(100)  # 100Hz

        while not stop_thread.is_set() and not rospy.is_shutdown():
            try:
                if not self.command_queue.empty(): #if the queue is not empty 
                    command = self.command_queue.get_nowait() #it immediately sends the command without waiting and also removes it from the queue
                    self.send_command(command)  

                    #se dovessi avere problemi di nuovo con ritardo delle prime posizioni prova a forzarle subito dopo comando
                    #for _ in range(5): #forza la posizione 5 volte
                    #   time.sleep(0.01)
                    #   self.get_position()

                else:
                    self.get_position() #if the queue is empty I continuously get the position
                    self.get_speed()
                    self.get_current()

            except Exception as e:
                rospy.logwarn(f"Errore nel loop comandi: {e}")

            rate.sleep()  # Attendi fino al prossimo ciclo


    def close(self):
        """Chiude la connessione TCP"""

        if self.sock:
            try:
                self.sock.close()
                rospy.loginfo("Connessione TCP chiusa")
            except Exception as e:
                rospy.logwarn(f"Errore durante chiusura socket: {e}")

        self.stop_thread_communication_manager()




if __name__ == '__main__':
    try:
        client = TcpClientNode()
        rate = rospy.Rate(2)  # 2Hz

        previous_command = ""
        
        stop_thread = threading.Event()
        thread = None

        while not rospy.is_shutdown():
            command = input("Enter command: ")

            # Start logging thread
            if command == "LOG DATA":
                stop_thread.clear()
                thread = threading.Thread(target=client.command_loop, args=(stop_thread,))
                thread.start()
                client.logging_control_pub.publish(String("started logging"))
                previous_command = command
                continue

            # Stop logging thread
            if command == "STOP":
                stop_thread.set()
                if thread is not None:
                    thread.join()
                client.logging_control_pub.publish(String("finished logging"))
                break

            # TRACK command: special handling
            if command == "TRACK":
                if thread is not None and thread.is_alive():
                    movements = [
                        "MOVE SP 100 C",
                        "MOVE SP 100 O",
                        "MOVE SP 30 C",
                        "MOVE SP 70 O",
                        "MOVE SP 100 C",
                        "MOVE SP 100 O"
                    ]

                    client.logging_control_pub.publish(String("movement"))
                    for i, move_cmd in enumerate(movements):
                        client.command_queue.put(move_cmd)
                        client.logging_control_pub.publish(String(move_cmd))
                        rospy.sleep(2.5 if i < 5 else 3)

                    stop_thread.set()
                    thread.join()
                    client.logging_control_pub.publish(String("finished logging"))
                else:
                    rospy.logwarn("⚠️ 'TRACK' requires active logging thread. Run 'LOG DATA' first.")
                previous_command = command
                continue

            # Any other command
            if command and command != previous_command and command not in ["LOG DATA", "STOP", "TRACK"]:
                if thread is not None and thread.is_alive():
                    client.command_queue.put(command)
                    client.logging_control_pub.publish(String(command))
                else:
                    ack = client.send_command(command)
                previous_command = command

            rate.sleep()

    except rospy.ROSInterruptException:
        pass

