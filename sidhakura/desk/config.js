// Public configuration only. The publishable key is safe in a browser: every table is protected by RLS,
// and staff powers come from app_metadata.role = "staff" on the signed-in user's JWT.
export const CONFIG = {
  supabaseUrl: 'https://yfdafbqlgxqzstmuumgz.supabase.co',
  publishableKey: 'sb_publishable_9EX_Uiw-mjSqheEZSfVbJg_Zk9ccLFl',
};
