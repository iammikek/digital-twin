<!-- Source: PHP Documentation, php/doc-en, reference/ssh2/functions/ssh2-auth-agent.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ssh2_auth_agent

Authenticate over SSH using the ssh agent

# Description

    bool ssh2_auth_agent(resource $session, string $username)

Authenticate over SSH using the ssh agent

> [!NOTE]
> The `ssh2_auth_agent` function will only be available when the ssh2 extension is compiled with libssh2 \>= 1.2.3.

# Parameters

`session`  
An SSH connection link identifier, obtained from a call to `ssh2_connect`.

`username`  
Remote user name.

# Return Values

# Examples

<div class="example">

<div class="title">

Authenticating with a ssh agent

</div>

```
<?php
$connection = ssh2_connect('shell.example.com', 22);

if (ssh2_auth_agent($connection, 'username')) {
  echo "Authentication Successful!\n";
} else {
  die('Authentication Failed...');
}
?>

   
```

</div>
