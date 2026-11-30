<!-- Source: PHP Documentation, php/doc-en, reference/event/eventhttprequest/sendreplystart.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventHttpRequest::sendReplyStart

Initiate a chunked reply

# Description

    void EventHttpRequest::sendReplyStart(int $code, string $reason)

Initiate a reply that uses `Transfer-Encoding` `chunked`.

This allows the caller to stream the reply back to the client and is useful when either not all of the reply data is immediately available or when sending very large replies.

The caller needs to supply data chunks with EventHttpRequest::sendReplyChunk and complete the reply by calling EventHttpRequest::sendReplyEnd.

# Parameters

`code`  
The HTTP response code to send.

`reason`  
A brief message to send with the response code.

# Return Values

# See Also

EventHttpRequest::sendReplyChunk

EventHttpRequest::sendReplyEnd
