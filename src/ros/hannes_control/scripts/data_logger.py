#!/usr/bin/env python3

import rospy
from std_msgs.msg import Float32, String
import time
import numpy as np
import matplotlib.pyplot as plt

# Array globali per salvare tempo, posizione, speed e corrente
log_pos = []
time_log_pos = []
useful_data_pos = []
useful_time_pos = []
log_sp = []
time_log_sp = []
useful_data_sp = []
useful_time_sp = []
log_cr = []
time_log_cr = []
useful_data_cr = []
useful_time_cr = []
flag_useful_data = False
command = ""

def callback_pos(msg):
    # Ogni volta che arriva un messaggio
    global log_pos, time_log_pos, useful_data_pos, flag_useful_data, start_time, relative_time

    now = rospy.get_time()  #tempo in secondi (float)
    log_pos.append(msg.data)
    time_log_pos.append(now)

    if flag_useful_data:
        useful_data_pos.append(log_pos[-1]) #riempie l'array useful_data con solo le posizioni utili quindi andando a registrarle
                                             #solo dopo aver ricevuto la flag "movement" da logging_control e in particolare inizia
                                             #a riempire con il penultimo valore di log[] per non perdere dati nel caso di delay
        
        relative_time = time.monotonic() - start_time   #calcola il tempo relativo da quando è stata ricevuta la flag "movement"
        useful_time_pos.append(relative_time)               #riempie l'array useful_time con il tempo utile

    ##rospy.loginfo(f"[{now:.2f}] Posizione ricevuta: {msg.data}")

def callback_sp(msg):
    global log_sp, time_log_sp, useful_data_sp, flag_useful_data, start_time, relative_time

    now = rospy.get_time()  
    log_sp.append(msg.data)
    time_log_sp.append(now)

    if flag_useful_data:
        useful_data_sp.append(log_sp[-1])
        
        relative_time = time.monotonic() - start_time   
        useful_time_sp.append(relative_time)               


def callback_cr(msg):
    global log_cr, time_log_cr, useful_data_cr, flag_useful_data, start_time, relative_time

    now = rospy.get_time()  
    log_cr.append(msg.data)
    time_log_cr.append(now)

    if flag_useful_data:
        useful_data_cr.append(log_cr[-1])
        
        relative_time = time.monotonic() - start_time   
        useful_time_cr.append(relative_time) 

def logging_control_callback(msg):
    global flag_useful_data, useful_time, start_time, command

    if msg.data == "started logging":
        rospy.loginfo("Stanno arrivando dati...")

    elif msg.data == "movement":
        rospy.loginfo("Stanno arrivando i dati utili:")
        start_time = time.monotonic()
        flag_useful_data = True

    elif msg.data == "finished logging":
        rospy.loginfo("Fine logging di dati.")
    
    else :
        command = msg.data
        rospy.loginfo(f"{command}")

def listener():
    rospy.init_node('position_listener', anonymous=True)

    rospy.Subscriber('/hand/position', Float32, callback_pos)                   #subscribes to position logger topic
    rospy.Subscriber('/hand/speed', Float32, callback_sp)
    rospy.Subscriber('/hand/current', Float32, callback_cr)
    rospy.Subscriber('/hand/logging_control', String, logging_control_callback) #subscribes to logging control topic
    
    rospy.loginfo("Listener avviato. Ascolto su /hand/...")

    rospy.on_shutdown(plot_function)  # salva i dati quando il nodo viene chiuso
    rospy.spin()  # resta in attesa finché ROS è attivo

def plot_function():

    # with open(f"GRASP_EVIDENZ_SPEED.csv", "w") as f:
    #     f.write("Time_POS, Position, Time_SP, Speed, Time_CR, Current\n")
    #     for t_p, p, t_s, s, t_c, c in zip(useful_time_pos, useful_data_pos, useful_time_sp, useful_data_sp, useful_time_cr, useful_data_cr):
    #         f.write(f"{t_p:.4f},  {p:.2f},  {t_s:.4f},  {s:.2f},  {t_c:.4f},  {c:.2f}\n")

    # with open(f"{command}.csv", "w") as f:
    #     f.write("Time_CR, Current\n")
    #     for t_p, p in zip(useful_time_pos, useful_data_pos):
    #         f.write(f"{t_p:.4f},  {p:.2f}\n")

    with open(f"GRASP_BICCHIERE_ROTTO.csv", "w") as f:
        f.write("Time_POS, Position, Time_CR, Current\n")
        for t_p, p, t_c, c in zip(useful_time_pos, useful_data_pos, useful_time_cr, useful_data_cr):
            f.write(f"{t_p:.4f},  {p:.2f},  {t_c:.4f},  {c:.2f}\n")

    rospy.loginfo("Dati utili salvati su {command}.csv")

if __name__ == '__main__':
    try:
        listener()

    except rospy.ROSInterruptException:
        pass
