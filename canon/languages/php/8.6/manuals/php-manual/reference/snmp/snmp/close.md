<!-- Source: PHP Documentation, php/doc-en, reference/snmp/snmp/close.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SNMP::close

Close

SNMP

session

# Description

    bool SNMP::close()

Frees previously allocated SNMP session object.

# Parameters

# Return Values

# Examples

<div id="snmp.close.example.basic" class="example">

<div class="title">

SNMP::close example

</div>

```
<?php
  $session = new SNMP(SNMP::VERSION_1, "127.0.0.1", "public");
  # ...
  # get, walk, etc goes here
  # ...
  $session->close();
?>

   
```

</div>

# See Also

SNMP::\_\_construct
