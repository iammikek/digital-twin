<!-- Source: PHP Documentation, php/doc-en, reference/gnupg/functions/gnupg-seterrormode.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gnupg_seterrormode

Sets the mode for error_reporting

# Description

    void gnupg_seterrormode(resource $identifier, int $errormode)

Sets the mode for [error_reporting](#ini.error-reporting).

# Parameters

`identifier`  

`errormode`  
The error mode.

`errormode` takes a constant indicating what type of error_reporting should be used. The possible values are `GNUPG_ERROR_WARNING`, `GNUPG_ERROR_EXCEPTION` and `GNUPG_ERROR_SILENT`. By default `GNUPG_ERROR_SILENT` is used.

# Return Values

# Examples

<div class="example">

<div class="title">

Procedural `gnupg_seterrormode` example

</div>

```
<?php
$res = gnupg_init();
gnupg_seterrormode($res,GNUPG_ERROR_WARNING); // raise a PHP-Warning in case of an error
?>

    
```

</div>

<div class="example">

<div class="title">

OO `gnupg_seterrormode` example

</div>

```
<?php
$gpg = new gnupg();
$gpg->seterrormode(gnupg::ERROR_EXCEPTION); // throw an exception in case of an error
?>

    
```

</div>
