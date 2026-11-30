<!-- Source: PHP Documentation, php/doc-en, reference/solr/solrclient.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Used to send requests to a Solr server. Currently, cloning and serialization of SolrClient instances is not supported.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

SolrClient

</div>

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

SolrClient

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

SolrClient::SEARCH_SERVLET_TYPE

</div>

<div data-wrapper="1" role="class">

1

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

SolrClient::UPDATE_SERVLET_TYPE

</div>

<div data-wrapper="1" role="class">

2

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

SolrClient::THREADS_SERVLET_TYPE

</div>

<div data-wrapper="1" role="class">

4

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

SolrClient::PING_SERVLET_TYPE

</div>

<div data-wrapper="1" role="class">

8

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

SolrClient::TERMS_SERVLET_TYPE

</div>

<div data-wrapper="1" role="class">

16

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

SolrClient::SYSTEM_SERVLET_TYPE

</div>

<div data-wrapper="1" role="class">

32

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

SolrClient::DEFAULT_SEARCH_SERVLET

</div>

<div data-wrapper="1" role="class">

select

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

SolrClient::DEFAULT_UPDATE_SERVLET

</div>

<div data-wrapper="1" role="class">

update

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

SolrClient::DEFAULT_THREADS_SERVLET

</div>

<div data-wrapper="1" role="class">

admin/threads

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

SolrClient::DEFAULT_PING_SERVLET

</div>

<div data-wrapper="1" role="class">

admin/ping

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

SolrClient::DEFAULT_TERMS_SERVLET

</div>

<div data-wrapper="1" role="class">

terms

</div>

<div data-wrapper="1" role="class">

const

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

SolrClient::DEFAULT_SYSTEM_SERVLET

</div>

<div data-wrapper="1" role="class">

admin/system

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Predefined Constants

<div data-wrapper="1" role="class">

`SolrClient::SEARCH_SERVLET_TYPE`  
Used when updating the search servlet.

`SolrClient::UPDATE_SERVLET_TYPE`  
Used when updating the update servlet.

`SolrClient::THREADS_SERVLET_TYPE`  
Used when updating the threads servlet.

`SolrClient::PING_SERVLET_TYPE`  
Used when updating the ping servlet.

`SolrClient::TERMS_SERVLET_TYPE`  
Used when updating the terms servlet.

`SolrClient::SYSTEM_SERVLET_TYPE`  
Used when retrieving system information from the system servlet.

`SolrClient::DEFAULT_SEARCH_SERVLET`  
This is the initial value for the search servlet.

`SolrClient::DEFAULT_UPDATE_SERVLET`  
This is the initial value for the update servlet.

`SolrClient::DEFAULT_THREADS_SERVLET`  
This is the initial value for the threads servlet.

`SolrClient::DEFAULT_PING_SERVLET`  
This is the initial value for the ping servlet.

`SolrClient::DEFAULT_TERMS_SERVLET`  
This is the initial value for the terms servlet used for the TermsComponent

`SolrClient::DEFAULT_SYSTEM_SERVLET`  
This is the initial value for the system servlet used to obtain Solr Server information

</div>
