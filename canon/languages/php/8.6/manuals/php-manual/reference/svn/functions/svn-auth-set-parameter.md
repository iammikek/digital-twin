<!-- Source: PHP Documentation, php/doc-en, reference/svn/functions/svn-auth-set-parameter.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

svn_auth_set_parameter

Sets an authentication parameter

# Description

    void svn_auth_set_parameter(string $key, string $value)

Sets authentication parameter at `key` to `value`. For a list of valid keys and their meanings, consult the [authentication constants list](#svn.constants.auth).

# Parameters

`key`  
String key name. Use the [authentication constants](#svn.constants.auth) defined by this extension to specify a key.

`value`  
String value to set to parameter at key. Format of value varies with the parameter.

# Return Values

# Examples

<div class="example">

<div class="title">

Default authentication example

</div>

This example configures SVN so that the default username to use is 'Bob' and the default password is 'abc123':

```
<?php
svn_auth_set_parameter(SVN_AUTH_PARAM_DEFAULT_USERNAME, 'Bob');
svn_auth_set_parameter(SVN_AUTH_PARAM_DEFAULT_PASSWORD, 'abc123');
?>

   
```

</div>

# Notes

# See Also

svn_auth_get_parameter

Authentication constants
