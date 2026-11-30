<!-- Source: PHP Documentation, php/doc-en, reference/ssh2/functions/ssh2-auth-password.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ssh2_auth_password

Authenticate over SSH using a plain password

# Description

    bool ssh2_auth_password(resource $session, string $username, string $password)

Authenticate over SSH using a plain password. Since version 0.12 this function also supports keyboard_interactive method.

# Parameters

`session`  
An SSH connection link identifier, obtained from a call to `ssh2_connect`.

`username`  
Remote user name.

`password`  
Password for `username`

# Return Values

# Examples

<div class="example">

<div class="title">

Authenticating with a password

</div>

```
<?php
$connection = ssh2_connect('shell.example.com', 22);

if (ssh2_auth_password($connection, 'username', 'secret')) {
  echo "Authentication Successful!\n";
} else {
  die('Authentication Failed...');
}
?>

   
```

</div>
