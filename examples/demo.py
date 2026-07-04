from src.model import AntNAS
a = AntNAS()
print('Selected path:', a.pathfind(['input_to_conv', 'conv_to_relu']))