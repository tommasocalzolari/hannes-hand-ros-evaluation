#!/usr/bin/env python3

import rospy
import socket
import subprocess
import os
import signal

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

        except Exception as e:
            rospy.logerr(f"Errore di connessione: {e}")
            

    def start_communication_manager(self):
        """Esegue l'app Hannes_Interface_ConsoleApp"""

        try:
            self.external_proc = subprocess.Popen(['/home/developer/catkin_ws/src/HANNES_ubuntu/publish/Hannes_Interface_ConsoleApp'],preexec_fn=os.setsid)
            rospy.loginfo("Hannes_Interface_ConsoleApp avviato")
        except Exception as e:
            rospy.logerr(f"Errore avviando Hannes_Interface_ConsoleApp: {e}")


    def stop_communication_manager(self):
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
            rospy.loginfo(f"Comando inviato: {command_str.strip()}")
            # rospy.sleep(1)  
            ack = self.sock.recv(1024).decode('utf-8').strip()
            rospy.loginfo(f"Ack ricevuto: {ack}")
            return ack

        except Exception as e:
            rospy.logerr(f"Errore durante invio/ricezione: {e}")
            return None
            

    def close(self):
        """Chiude la connessione TCP"""

        if self.sock:
            try:
                self.sock.close()
                rospy.loginfo("Connessione TCP chiusa")
            except Exception as e:
                rospy.logwarn(f"Errore durante chiusura socket: {e}")

        self.stop_communication_manager()





if __name__ == '__main__':
    try:
        client = TcpClientNode()
        rate = rospy.Rate(1)  # 1 Hz

        previous_command = ""
        
        while not rospy.is_shutdown():

            command = input("Enter command: ") 

            if command and command != previous_command:
                ack = client.send_command(command)
                previous_command = command

            rate.sleep()

    except rospy.ROSInterruptException:
        pass
