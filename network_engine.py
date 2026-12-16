import socket

def get_domain_ip(domain):

   try:
      return socket.gethostbyname(domain)
   except socket.gaierror:
      return None

print(get_domain_ip("google.com"))
print(get_domain_ip("thisdomainshouldnotexist12345.com"))