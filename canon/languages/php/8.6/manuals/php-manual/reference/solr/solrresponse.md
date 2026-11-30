<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrresponse.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Represents a response from the Solr server.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

SolrResponse

</div>

<div data-wrapper="1" role="class">

abstract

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

SolrResponse::PARSE_SOLR_OBJ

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

SolrResponse::PARSE_SOLR_DOC

</div>

<div data-wrapper="1" role="class">

1

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

http_status

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

parser_mode

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

bool

</div>

<div data-wrapper="1" role="class">

success

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

http_status_message

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

http_request_url

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

http_raw_request_headers

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

http_raw_request

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

http_raw_response_headers

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

http_raw_response

</div>

<div data-wrapper="1" role="class">

protected

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

http_digested_response

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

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
A string of raw headers sent during the request.

`http_raw_request`  
The raw request sent to the server

`http_raw_response_headers`  
Response headers from the Solr server.

`http_raw_response`  
The response message from the server.

`http_digested_response`  
The response in PHP serialized format.

</div>

# Predefined Constants

## SolrResponse Class Constants

<div data-wrapper="1" role="class">

`SolrResponse::PARSE_SOLR_OBJ`  
Documents should be parsed as SolrObject instances

`SolrResponse::PARSE_SOLR_DOC`  
Documents should be parsed as SolrDocument instances.

</div>
