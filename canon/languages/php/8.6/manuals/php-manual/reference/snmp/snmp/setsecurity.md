<!-- Source: PHP Documentation, php/doc-en, reference/snmp/snmp/setsecurity.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SNMP::setSecurity

Configures security-related

SNMP

v3 session parameters

# Description

    bool SNMP::setSecurity(string $securityLevel, [string $authProtocol = ""], [string $authPassphrase = ""], [string $privacyProtocol = ""], [string $privacyPassphrase = ""], [string $contextName = ""], [string $contextEngineId = ""])

setSecurity configures security-related session parameters used in SNMP protocol version 3

# Parameters

`securityLevel`  

`authProtocol`  

`authPassphrase`  

`privacyProtocol`  

`privacyPassphrase`  

`contextName`  
the context name

`contextEngineId`  
the context EngineID

# Return Values

# Changelog

| Version | Description |
|---------|-------------|

# Examples

<div id="snmp.setsecurity.example.basic" class="example">

<div class="title">

SNMP::setSecurity example

</div>

```
<?php
  $session = new SNMP(SNMP::VERSION_3, $hostname, $rwuser, $timeout, $retries);
  $session->setSecurity('authPriv', 'MD5', $auth_pass, 'AES', $priv_pass, '', 'aeeeff');
?>

   
```

</div>

# See Also

SNMP::\_\_construct
