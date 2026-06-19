#!/usr/bin/env python3
import rospy
from std_msgs.msg import Float32, String
import time
import math

def mock_publisher():
    rospy.init_node('mock_prosthesis_publisher', anonymous=True)

    pos_pub = rospy.Publisher('/hand/position', Float32, queue_size=10)
    control_pub = rospy.Publisher('/hand/logging_control', String, queue_size=10)

    rate = rospy.Rate(50)  # 50 Hz
    time.sleep(2)  # buffer per far partire il logger

    control_pub.publish(String("started logging"))

    movement_sent = False
    finished_sent = False

    for i in range(250):  # 5 secondi a 50 Hz
        t = i / 50.0

        # Sigmoide per posizione
        k = 5
        position = 100 / (1 + math.exp(-k * (t - 1.5)))
        pos_pub.publish(Float32(position))

        # Invia "movement" solo una volta
        if t > 1.0 and not movement_sent:
            control_pub.publish(String("movement"))
            movement_sent = True

        # Invia "finished logging" solo una volta
        if t > 4.0 and not finished_sent:
            control_pub.publish(String("finished logging"))
            finished_sent = True

        rate.sleep()

    rospy.loginfo("Mock completato.")

if __name__ == '__main__':
    try:
        mock_publisher()
    except rospy.ROSInterruptException:
        pass
