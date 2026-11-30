<!-- Source: PHP Documentation, php/doc-en, reference/soap/soapclient/dorequest.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SoapClient::\_\_doRequest

Performs a SOAP request

# Description

    string SoapClient::__doRequest(string $request, string $location, string $action, int $version, [bool $oneWay = false], [string $uriParserClass = null])

Performs SOAP request over HTTP.

This method can be overridden in subclasses to implement different transport layers, perform additional XML processing or other purpose.

# Parameters

`request`  
The XML SOAP request.

`location`  
The URL to request.

`action`  
The SOAP action.

`version`  
The SOAP version.

`oneWay`  
If `oneWay` is set to `true`, this method returns nothing. Use this where a response is not expected.

`uriParserClass`  
The classname to use for parsing the redirection URI when a `"Location"` header is received in the response, or `null` to use the default, `parse_url` based parsing.

# Return Values

The XML SOAP response.

# Changelog

| Version | Description                                                |
|---------|------------------------------------------------------------|
| 8.5.0   | The optional parameter `uriParserClass` has been added.    |
| 8.0.0   | The type of `oneWay` is `bool` now; formerly it was `int`. |

# Examples

<div class="example">

<div class="title">

`SoapClient::__doRequest` example

</div>

```
<?php

function Add($x, $y)
{
    return $x + $y;
}

class LocalSoapClient extends SoapClient
{
    private $server;

    public function __construct($wsdl, $options)
    {
        parent::__construct($wsdl, $options);
        $this->server = new SoapServer($wsdl, $options);
        $this->server->addFunction('Add');
    }

    public function __doRequest(
        $request,
        $location,
        $action,
        $version,
        $one_way = false,
        $uriParserClass = null,
    ): ?string {
        ob_start();
        $this->server->handle($request);
        $response = ob_get_contents();
        ob_end_clean();

        return $response;
    }
}

$x = new LocalSoapClient(
    null,
    [
        'location' => 'test://',
        'uri' => 'http://testuri.org',
    ]
);

var_dump($x->Add(3, 4));

?>

    
```

</div>
