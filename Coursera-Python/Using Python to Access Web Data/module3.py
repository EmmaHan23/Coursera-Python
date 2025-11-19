import socket

def get_http_headers():
    try:
        # Create a socket
        mysock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # Connect to the server on port 80
        mysock.connect(('data.pr4e.org', 80))
        
        # Send HTTP GET request
        cmd = 'GET http://data.pr4e.org/intro-short.txt HTTP/1.0\r\n\r\n'.encode()
        mysock.send(cmd)
        
        headers_received = []
        data_received = b""
        
        while True:
            data = mysock.recv(512)
            if len(data) < 1:
                break
            data_received += data
        
        # Decode and split headers from body
        response = data_received.decode()
        header_end = response.find('\r\n\r\n')
        headers = response[:header_end]
        body = response[header_end+4:]
        
        print("Full Response Headers:")
        print(headers)
        print("\nBody:")
        print(body)
        
        # Parse specific headers
        header_lines = headers.split('\r\n')
        for line in header_lines:
            if line.startswith('Last-Modified:'):
                print(f"\nLast-Modified: {line.split(': ')[1]}")
            elif line.startswith('ETag:'):
                print(f"ETag: {line.split(': ')[1]}")
            elif line.startswith('Content-Length:'):
                print(f"Content-Length: {line.split(': ')[1]}")
            elif line.startswith('Cache-Control:'):
                print(f"Cache-Control: {line.split(': ')[1]}")
            elif line.startswith('Content-Type:'):
                print(f"Content-Type: {line.split(': ')[1]}")
        
        mysock.close()
        
    except Exception as e:
        print(f"An error occurred: {e}")

# Run the function
get_http_headers()