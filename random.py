import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

PI = 3.14159265358

class TurtleController(Node):
    def __init__(self):
        super().__init__('turtle_controller')
        self.publisher = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        timer_period = 1  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.time = 0

    def create_twist(self, linear_x, angular_z):
        msg = Twist()
        msg.linear.x = linear_x
        msg.angular.z = angular_z
        return msg

    def get_twist_msg(self):
        match self.time:
            case 0:
                msg = self.create_twist(-4.0, 0.0)
            case 1:
                msg = self.create_twist(0.0, PI / 2.0)
            #B
            case 2:
                msg = self.create_twist(2.0, 0.0)
            case 3:
                msg = self.create_twist(0.0, -PI / 2.0)
            case 4:
                msg = self.create_twist(0.75, 0.0)
            case 5:
                msg = self.create_twist(0.0, -PI / 2.0)
            case 6:
                msg = self.create_twist(1.0, 0.0)
            case 7:
                msg = self.create_twist(0.0, -PI / 2.0)
            case 8:
                msg = self.create_twist(0.75, 0.0)
            case 9:
                msg = self.create_twist(0.0, PI)
            case 10:
                msg = self.create_twist(0.75, 0.0)
            case 11:
                msg = self.create_twist(0.0, -PI / 2.0)
            case 12:
                msg = self.create_twist(1.0, 0.0)
            case 13:
                msg = self.create_twist(0.0, PI / 2.0)
            case 14:
                msg = self.create_twist(0.25, 0.0)
            #A
            case 15:
                msg = self.create_twist(0.0, 3.0 * PI / 8.0)
            case 16:
                msg = self.create_twist(2.2, 0.0)
            case 17:
                msg = self.create_twist(0.0, -3.0 * PI / 4.0)
            case 18:
                msg = self.create_twist(0.85, 0.0)
            case 19:
                msg = self.create_twist(0.0, -5.0 * PI / 8.0)
            case 20:
                msg = self.create_twist(0.8, 0.0)
            case 21:
                msg = self.create_twist(0.0, PI)
            case 22:
                msg = self.create_twist(0.8, 0.0)
            case 23:
                msg = self.create_twist(0.0, -3.0 * PI / 8.0)
            case 24:
                msg = self.create_twist(1.35, 0.0)
            case 25:
                msg = self.create_twist(0.0, 3.0 * PI / 8.0)
            case 26:
                msg = self.create_twist(0.25, 0.0)
            #M
            case 27:
                msg = self.create_twist(0.0, PI / 2.0)
            case 28:
                msg = self.create_twist(2.0, 0.0)
            case 29:
                msg = self.create_twist(0.0, - 7.0 * PI / 8.0)
            case 30:
                msg = self.create_twist(0.85, 0.0)
            case 31:
                msg = self.create_twist(0.0, 6.0 * PI / 8.0)
            case 32:
                msg = self.create_twist(0.85, 0.0)
            case 33:
                msg = self.create_twist(0.0, -7.0 * PI / 8.0)
            case 34:
                msg = self.create_twist(2.0, 0.0)
            case 35:
                msg = self.create_twist(0.0, PI / 2.0)
            case 36:
                msg = self.create_twist(0.25, 0.0)
            #A
            case 37:
                msg = self.create_twist(0.0, 3.0 * PI / 8.0)
            case 38:
                msg = self.create_twist(2.2, 0.0)
            case 39:
                msg = self.create_twist(0.0, -3.0 * PI / 4.0)
            case 40:
                msg = self.create_twist(0.85, 0.0)
            case 41:
                msg = self.create_twist(0.0, -5.0 * PI / 8.0)
            case 42:
                msg = self.create_twist(0.8, 0.0)
            case 43:
                msg = self.create_twist(0.0, PI)
            case 44:
                msg = self.create_twist(0.8, 0.0)
            case 45:
                msg = self.create_twist(0.0, -3.0 * PI / 8.0)
            case 46:
                msg = self.create_twist(1.35, 0.0)
            case 47:
                msg = self.create_twist(0.0, 3.0 * PI / 8.0)
            case 48:
                msg = self.create_twist(0.25, 0.0)
            case _:
                msg = self.create_twist(0.0, 0.0)

        return msg
    
    def timer_callback(self):
        msg = self.get_twist_msg()       
        self.publisher.publish(msg)
        self.time += 1
        print("time: {}".format(self.time))

def main(args=None):
    rclpy.init(args=args)

    turtle_controller = TurtleController()

    rclpy.spin(turtle_controller)

    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    turtle_controller.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
