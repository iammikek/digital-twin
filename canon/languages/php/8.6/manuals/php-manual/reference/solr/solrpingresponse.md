<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrpingresponse.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Represents a response to a ping request to the server

</div>

# Class synopsis

<div data-wrapper="1" role="class">

SolrPingResponse

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

SolrPingResponse

</div>

<div data-wrapper="1" role="class">

extends

</div>

<div data-wrapper="1" role="class">

SolrResponse

</div>

<div role="class" data-wrapper="1" role="comment">

Constants

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

SolrPingResponse::PARSE_SOLR_OBJ

</div>

<div data-wrapper="1" role="class">

0

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

SolrPingResponse::PARSE_SOLR_DOC

</div>

<div data-wrapper="1" role="class">

1

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

<div role="class" data-wrapper="1" role="comment">

Inherited methods

</div>

# Properties

<div data-wrapper="1" role="class">

`http_status`  
The http status of the response.

`parser_mode`  
Whether to parse the solr documents as SolrObject or SolrDocument instances.

`success`  
Was there an error during the request

`http_status_message`  
Detailed message on http status

`http_request_url`  
The request URL

`http_raw_request_headers`  
A string of raw headers sent during the request

`http_raw_request`  
The raw request sent to the server

`http_raw_response_headers`  
Response headers from the Solr server

`http_raw_response`  
The response message from the server

`http_digested_response`  
The response in PHP serialized format.

</div>

# Predefined Constants

## SolrPingResponse Class Constants

<div data-wrapper="1" role="class">

`SolrPingResponse::PARSE_SOLR_OBJ`  
Documents should be parsed as SolrObject instances

`SolrPingResponse::PARSE_SOLR_DOC`  
Documents should be parsed as SolrDocument instances.

</div>
