from rest_framework import serializers
from .models import FirewallRequest, AuditLogEntry
        
class FirewallRequestSerializer(serializers.ModelSerializer):
    reviewed_by = serializers.StringRelatedField(read_only=True)
    class Meta:
        model = FirewallRequest
        fields = ['id', 'title', 'requester', 'source_ip', 'destination_ip', 'port', 'protocol', 'justification', 'rule_purpose', 'status', 'reviewed_by', 'review_comment', 'created_at']
        read_only_fields = ['requester', 'status', 'review_comment', 'created_at']     ##This line should prevent users from setting their own status or dates. This is one of the mitigations I mentioned.
        
class AuditLogEntrySerializer(serializers.ModelSerializer):
    class Meta:
        model = AuditLogEntry
        fields = ['id', 'timestamp', 'user', 'action', 'target', 'details']