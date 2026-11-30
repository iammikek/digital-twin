<!-- Source: PHP Documentation, php/doc-en, reference/session/sessionupdatetimestamphandlerinterface/updatetimestamp.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SessionUpdateTimestampHandlerInterface::updateTimestamp

Update timestamp

# Description

    bool SessionUpdateTimestampHandlerInterface::updateTimestamp(string $id, string $data)

Updates the last modification timestamp of the session. This function is automatically executed when a session is updated.

# Parameters

`id`  
The session ID.

`data`  
The session data. The serialized session data may be used to determine whether the session data has changed and therefore should be updated.

# Return Values

Returns `true` if the timestamp was updated, `false` otherwise. Note that this value is returned internally to PHP for processing.
