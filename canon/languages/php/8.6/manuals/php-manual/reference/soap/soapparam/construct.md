<!-- Source: PHP Documentation, php/doc-en, reference/soap/soapparam/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SoapParam::\_\_construct

SoapParam constructor

# Description

<div data-wrapper="1" role="SoapParam">

public

</div>

<div data-wrapper="1" role="SoapParam">

SoapParam::\_\_construct

</div>

<div data-wrapper="1" role="SoapParam">

mixed

</div>

<div data-wrapper="1" role="SoapParam">

data

</div>

<div data-wrapper="1" role="SoapParam">

string

</div>

<div data-wrapper="1" role="SoapParam">

name

</div>

Constructs a new `SoapParam` object.

# Parameters

`data`  
The data to pass or return. This parameter can be passed directly as PHP value, but in this case it will be named as `paramN` and the SOAP service may not understand it.

`name`  
The parameter name.

# Examples

<div class="example">

<div class="title">

`SoapParam::__construct` example

</div>

```
<?php
$client = new SoapClient(null,array('location' => "http://localhost/soap.php",
                                    'uri'      => "http://test-uri/"));
$client->SomeFunction(new SoapParam($a, "a"),
                      new SoapParam($b, "b"),
                      new SoapParam($c, "c"));
?>

    
```

</div>

# See Also

SoapClient::\_\_soapCall, SoapVar::\_\_construct
