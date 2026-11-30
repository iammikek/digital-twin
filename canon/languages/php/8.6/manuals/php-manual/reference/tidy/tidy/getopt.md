<!-- Source: PHP Documentation, php/doc-en, reference/tidy/tidy/getopt.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

tidy::getOpt

tidy_getopt

Returns the value of the specified configuration option for the tidy document

# Description

    string tidy::getOpt(string $option)

    string tidy_getopt(tidy $tidy, string $option)

Returns the value of the specified `option` for the specified tidy `tidy`.

# Parameters

`tidy`  

`option`  
You will find a list with each configuration option and their types at: <https://api.html-tidy.org/#quick-reference>.

# Return Values

Returns the value of the specified `option`. The return type depends on the type of the specified one.

# Examples

<div class="example">

<div class="title">

`tidy_getopt` example

</div>

```
<?php

$html ='
<html><head><title>Title</title></head>
<body>

<p><img src="img.png"></p>

</body></html>';

$config = array('accessibility-check' => 3,
                'alt-text' => 'some text');

$tidy = new tidy();
$tidy->parseString($html, $config);


var_dump($tidy->getOpt('accessibility-check')); //integer
var_dump($tidy->getOpt('lower-literals')); //boolean
var_dump($tidy->getOpt('alt-text')); //string

?>

    
```

    int(3)
    bool(true)
    string(9) "some text"

        

</div>
