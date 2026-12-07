export type ProjectStatus='Completed'|'In Progress'|'Charged & Handed Over'|'Civil & Electrical';
export interface Project {id:number;title:string;location:string;capacity_mw:string|number;status:ProjectStatus;work_done:string;client:string;image:string|null;is_seed:boolean;is_approved:boolean;created_at:string}
export interface TeamRole {role:string;count:number;order:number}
export interface Tool {name:string;quantity:string;order:number}
export interface Stats {total_mw:number;project_count:number;team_total:number;states_count:number}
export interface Enquiry {id:number;name:string;phone:string;message:string;status:'New'|'Contacted';created_at:string}
