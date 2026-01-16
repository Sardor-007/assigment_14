def load_server_config(config_list):
    config={}
    for config in config_list:
      ip_address=config["ip_adress"]
      hostname=config["hostname"]
      config["ip_adress"]=hostname
      return config
def check_network_status(config_dict, active_ips):
   expected = set(config_dict.keys())
   actual = set(active_ips)
   missing = set()  
   for item in expected:
        if item not in actual:
            missing.add(item)
def create_outage_alert(config_dict, offline_set):
    alert=[]
    for server in config_dict:
        ip = server['ip_address']
        hostname = server['hostname']
    if ip not in server:
        alert.append("CRITICAL: " + hostname + " is DOWN (" + ip + ")")
        alert.sort()

    return alert
config = [
    {'ip_address': "192.168.1.5", 'hostname': "Database-01"},
    {'ip_address': "192.168.1.6", 'hostname': "Web-01"},
    {'ip_address': "192.168.1.7", 'hostname': "Cache-01"}
]

pings = ["192.168.1.6", "192.168.1.7", "10.0.0.1"]

print(create_outage_alert(config, pings))