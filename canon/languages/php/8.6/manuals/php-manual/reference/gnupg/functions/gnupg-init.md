<!-- Source: PHP Documentation, php/doc-en, reference/gnupg/functions/gnupg-init.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

gnupg_init

Initialize a connection

# Description

    resource gnupg_init([array $options = null])

# Parameters

`options`  
Must be an associative array. It is used to change the default configuration of the crypto engine.

| key | type | description |
|----|----|----|
| file_name | `string` | It is the file name of the executable program implementing this protocol which is usually path of the `gpg` executable. |
| home_dir | `string` | It is the directory name of the configuration directory. It also overrides `GNUPGHOME` environment variable that is used for the same purpose. |

Configuration overrides

# Return Values

A GnuPG `resource` connection used by other GnuPG functions.

# Changelog

| Version          | Description                        |
|------------------|------------------------------------|
| PECL gnupg 1.5.0 | The `options` parameter was added. |

# Examples

<div class="example">

<div class="title">

Procedural `gnupg_init` example with default setting

</div>

```
<?php
$res = gnupg_init();
?>

    
```

</div>

<div class="example">

<div class="title">

Procedural `gnupg_init` example with overridden file name and home dir

</div>

```
<?php
$res = gnupg_init(["file_name" => "/usr/bin/gpg2", "home_dir" => "/var/www/.gnupg"]);
?>

    
```

</div>

<div class="example">

<div class="title">

OO gnupg initializer example with default setting

</div>

```
<?php
$gpg = new gnupg();
?>

    
```

</div>

<div class="example">

<div class="title">

OO gnupg initializer example with overridden file name and home dir

</div>

```
<?php
$gpg = new gnupg(["file_name" => "/usr/bin/gpg2", "home_dir" => "/var/www/.gnupg"]);
?>

    
```

</div>
