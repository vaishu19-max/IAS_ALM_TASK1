with open('sample1mb.txt', 'wb') as f:
    f.write(b'A' * 1024 * 1024)

import os
print('File created successfully')
print('File size:', os.path.getsize('sample1mb.txt'), 'bytes')