<!-- Source: PHP Documentation, php/doc-en, reference/gnupg/examples.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Examples

## Clearsign text

This example will clearsign a given text.

<div class="example">

<div class="title">

gnupg clearsign example (procedural)

</div>

```
<?php
// init gnupg
$res = gnupg_init();
// not really needed. Clearsign is default
gnupg_setsignmode($res,GNUPG_SIG_MODE_CLEAR);
// add key with passphrase 'test' for signing
gnupg_addsignkey($res,"8660281B6051D071D94B5B230549F9DC851566DC","test");
// sign
$signed = gnupg_sign($res,"just a test");
echo $signed;
?>

   
```

</div>

<div class="example">

<div class="title">

gnupg clearsign example (OO)

</div>

```
<?php
// new class
$gnupg = new gnupg();
// not really needed. Clearsign is default
$gnupg->setsignmode(gnupg::SIG_MODE_CLEAR);
// add key with passphrase 'test' for signing
$gnupg->addsignkey("8660281B6051D071D94B5B230549F9DC851566DC","test");
// sign
$signed = $gnupg->sign("just a test");
echo $signed;
?>

   
```

</div>

<div id="gnupg.keylistiterator" class="example">

<div class="title">

keylistiterator

</div>

This extension also comes with an Iterator for your keyring.

```
<?php
// create a new iterator for listing all public keys that matches 'example'
$iterator = new gnupg_keylistiterator("example");
foreach($iterator as $fingerprint => $userid){
    echo $fingerprint." -> ".$userid."\n";
}
?>

   
```

</div>
