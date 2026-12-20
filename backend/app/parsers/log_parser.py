import re
import hashlib
import ipaddress

from datetime import datetime, timezone

from backend.app.schemas.events import NormalizedEvent


class LogParser:

    def validate_ip(self, ip):
        try:
            return str(ipaddress.ip_address(ip))
        except ValueError:
            return None

    def make_id(self, value):
        return hashlib.sha256(
            value.encode()
        ).hexdigest()[:16]

    def parse_timestamp(self, value):
        if not value:
            raise ValueError("Timestamp is missing")

        dt = datetime.fromisoformat(
            value.replace("Z", "+00:00")
        )

        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)

        return dt.astimezone(timezone.utc).isoformat()

    def parse_ssh(self, raw):

        failed = re.search(
            r"Failed password for (?:invalid user )?(\S+) from ([\d.]+)",
            raw
        )

        accepted = re.search(
            r"Accepted \S+ for (\S+) from ([\d.]+)",
            raw
        )

        if failed:
            return {
                "source_ip": failed.group(2),
                "username": failed.group(1),
                "event_type": "login_failure",
                "success": False
            }

        if accepted:
            return {
                "source_ip": accepted.group(2),
                "username": accepted.group(1),
                "event_type": "login_success",
                "success": True
            }

        raise ValueError("Unrecognized SSH log")

    def parse_http(self, raw):

        pattern = (
            r'(\S+) \S+ \S+ \[([^\]]+)\] '
            r'"(\S+) (.*?) \S+" (\d{3})'
        )

        match = re.search(pattern, raw)

        if not match:
            raise ValueError("Invalid HTTP log")

        ip, timestamp, method, path, status = match.groups()

        dt = datetime.strptime(
            timestamp,
            "%d/%b/%Y:%H:%M:%S %z"
        )

        return {
            "source_ip": ip,
            "raw_timestamp": dt.isoformat(),
            "event_type": "http_request",
            "method": method,
            "path": path,
            "status_code": int(status)
        }

    def parse_ftp(self, raw):

        import json

        data = json.loads(raw)

        allowed = {
            "login_success",
            "login_failure",
            "file_upload",
            "file_download",
            "command"
        }

        if data.get("event_type") not in allowed:
            raise ValueError("Unsupported FTP event")

        return {
            "source_ip": data.get("source_ip"),
            "username": data.get("username"),
            "event_type": data.get("event_type"),
            "success": data.get("success"),
            "command": data.get("command"),
            "session_id": data.get("session_id"),
            "raw_timestamp": data.get("timestamp")
        }

    def parse_record(self, raw, service, timestamp=None):

        service = service.lower()

        if service == "ssh":
            data = self.parse_ssh(raw)

        elif service == "http":
            data = self.parse_http(raw)

        elif service == "ftp":
            data = self.parse_ftp(raw)

        else:
            raise ValueError("Unsupported service")

        ip = self.validate_ip(data.get("source_ip"))

        if not ip:
            raise ValueError("Invalid source IP")

        event_time = (
            timestamp
            or data.get("raw_timestamp")
        )

        event_time = self.parse_timestamp(event_time)

        event_id = self.make_id(
                f"{service}|{event_time}|{raw if isinstance(raw, str) else str(raw)}"
            )

        return NormalizedEvent(
            event_id=event_id,
            timestamp=event_time,
            source_ip=ip,
            service=service,
            event_type=data["event_type"],
            username=data.get("username"),
            session_id=data.get("session_id"),
            method=data.get("method"),
            path=data.get("path"),
            status_code=data.get("status_code"),
            success=data.get("success"),
            command=data.get("command"),
          raw_log=raw if isinstance(raw, str) else str(raw)
        )
