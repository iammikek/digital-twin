<!-- Source: PHP Documentation, php/doc-en, reference/mcrypt/functions/mcrypt-create-iv.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

mcrypt_create_iv

Creates an initialization vector (IV) from a random source

> [!WARNING]
> <div data-wrapper="1" role="alternatives">
>
> random_bytes
>
> </div>

# Description

    string mcrypt_create_iv(int $size, [int $source = MCRYPT_DEV_URANDOM])

Creates an initialization vector (IV) from a random source.

The IV is only meant to give an alternative seed to the encryption routines. This IV does not need to be secret at all, though it can be desirable. You even can send it along with your ciphertext without losing security.

# Parameters

`size`  
The size of the IV.

`source`  
The source of the IV. The source can be `MCRYPT_RAND` (system random number generator), `MCRYPT_DEV_RANDOM` (read data from `/dev/random`) and `MCRYPT_DEV_URANDOM` (read data from `/dev/urandom`). Prior to 5.3.0, `MCRYPT_RAND` was the only one supported on Windows.

Note that the default value of this parameter was `MCRYPT_DEV_RANDOM` prior to PHP 5.6.0.

> [!NOTE]
> Note that `MCRYPT_DEV_RANDOM` may block until more entropy is available.

# Return Values

Returns the initialization vector, or `false` on error.

# Examples

<div class="example">

<div class="title">

`mcrypt_create_iv` Example

</div>

```
<?php
    $size = mcrypt_get_iv_size(MCRYPT_CAST_256, MCRYPT_MODE_CFB);
    $iv = mcrypt_create_iv($size, MCRYPT_DEV_RANDOM);
?>

   
```

</div>

# See Also

http://www.ciphersbyritter.com/GLOSSARY.HTM#IV

http://www.quadibloc.com/crypto/co0409.htm

Chapter 9.3 of Applied Cryptography by Schneier (ISBN 0-471-11709-9)

random_bytes
