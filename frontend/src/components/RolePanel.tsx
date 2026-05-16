import { ShieldCheck } from "lucide-react";
import type { PortalRole } from "@/lib/portal-data";

export function RolePanel({ role }: { role: PortalRole }) {
  return (
    <article className="rolePanel">
      <h3>{role.name}</h3>
      <p>{role.purpose}</p>
      <ul className="permissionList">
        {role.permissions.map((permission) => (
          <li key={permission}>
            <ShieldCheck size={16} color="#2563eb" />
            {permission}
          </li>
        ))}
      </ul>
    </article>
  );
}
