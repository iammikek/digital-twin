<!-- Source: PHP Documentation, php/doc-en, reference/info/functions/get-current-user.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

get_current_user

Gets the name of the owner of the current PHP script

# Description

    string get_current_user()

Returns the name of the owner of the current PHP script.

# Parameters

# Return Values

Returns the username as a string.

# Examples

<div class="example">

<div class="title">

`get_current_user` example

</div>

```
<?php
echo 'Current script owner: ' . get_current_user();
?>

    
```

    Current script owner: SYSTEM

        

</div>

# See Also

`getmyuid`, `getmygid`, `getmypid`, `getmyinode`, `getlastmod`
