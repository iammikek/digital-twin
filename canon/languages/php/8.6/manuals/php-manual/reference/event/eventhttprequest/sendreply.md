<!-- Source: PHP Documentation, php/doc-en, reference/event/eventhttprequest/sendreply.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventHttpRequest::sendReply

Send an HTML reply to the client

# Description

    void EventHttpRequest::sendReply(int $code, string $reason, [EventBuffer $buf])

Send an HTML reply to the client. The body of the reply consists of data in optional `buf` parameter.

# Parameters

`code`  
The HTTP response code to send.

`reason`  
A brief message to send with the response code.

`buf`  
The body of the response.

# Return Values

# See Also

EventHttpRequest::sendError

EventHttpRequest::sendReplyChunk
