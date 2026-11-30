<!-- Source: PHP Documentation, php/doc-en, reference/gnupg/functions/gnupg-getengineinfo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gnupg_getengineinfo

Returns the engine info

# Description

    array gnupg_getengineinfo(resource $identifier)

# Parameters

`identifier`  

# Return Values

Returns an array with engine info consisting of `protocol`, `file_name` and `home_dir`.

# Examples

<div class="example">

<div class="title">

Procedural `gnupg_getengineinfo` example

</div>

```
<?php
$res = gnupg_init();
print_r(gnupg_getengineinfo($res));
?>

    
```

    array(3) {
      ["protocol"]=>
      int(0)
      ["file_name"]=>
      string(12) "/usr/bin/gpg"
      ["home_dir"]=>
      string(0) ""
    }

        

</div>

<div class="example">

<div class="title">

OO `gnupg_getengineinfo` example

</div>

```
<?php
$gpg = new gnupg(["file_name" => "/usr/bin/gpg2", "home_dir" => "/var/www/.gnupg"]);
print_r($gpg->getengineinfo());
?>

    
```

    array(3) {
      ["protocol"]=>
      int(0)
      ["file_name"]=>
      string(13) "/usr/bin/gpg2"
      ["home_dir"]=>
      string(15) "/var/www/.gnupg"
    }

        

</div>
