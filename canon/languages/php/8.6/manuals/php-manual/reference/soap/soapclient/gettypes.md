<!-- Source: PHP Documentation, php/doc-en, reference/soap/soapclient/gettypes.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SoapClient::\_\_getTypes

Returns a list of SOAP types

# Description

    array SoapClient::__getTypes()

Returns an array of types described in the WSDL for the Web service.

# Parameters

# Return Values

The `array` of SOAP types, detailing all structures and types.

A type restricted to a set of enumerated values is listed with those values in braces, for example `string enumItem {test1, test2}`.

# Changelog

| Version | Description |
|----|----|
| 8.5.0 | Enumerated values are now included in the description of the types that define them. |

# Examples

<div class="example">

<div class="title">

`SoapClient::__getTypes` example

</div>

```
<?php
$client = new SoapClient('http://soap.amazon.com/schemas3/AmazonWebServices.wsdl');
var_dump($client->__getTypes());
?>

    
```

    array(88) {
      [0]=>
      string(30) "ProductLine ProductLineArray[]"
      [1]=>
      string(85) "struct ProductLine {
     string Mode;
     string RelevanceRank;
     ProductInfo ProductInfo;
    }"
      [2]=>
      string(105) "struct ProductInfo {
     string TotalResults;
     string TotalPages;
     string ListName;
     DetailsArray Details;
    }"
    ...
      [85]=>
      string(32) "ShortSummary ShortSummaryArray[]"
      [86]=>
      string(121) "struct GetTransactionDetailsRequest {
     string tag;
     string devtag;
     string key;
     OrderIdArray OrderIds;
     string locale;
    }"
      [87]=>
      string(75) "struct GetTransactionDetailsResponse {
     ShortSummaryArray ShortSummaries;
    }"
    }

        

</div>

# See Also

SoapClient::\_\_construct
